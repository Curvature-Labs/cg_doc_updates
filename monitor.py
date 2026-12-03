#!/usr/bin/env python3
"""
CoinGlass API 文档监控系统
每日检查文档变化，发送 Discord 通知
"""

import copy
import json
import hashlib
import logging
import math
import re
import subprocess
import sys
import tempfile
import time
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from http.client import HTTPException
from logging.handlers import RotatingFileHandler
from pathlib import Path
from typing import Optional
from urllib.request import urlopen, Request
from urllib.error import HTTPError, URLError

# 配置
BASE_DIR = Path(__file__).parent
CONFIG_FILE = BASE_DIR / "config.json"
DATA_DIR = BASE_DIR / "data"
DOCS_DIR = BASE_DIR / "docs"
LOGS_DIR = BASE_DIR / "logs"

NAV_STRUCTURE_FILE = DATA_DIR / "nav_structure.json"
CONTENT_HASHES_FILE = DATA_DIR / "content_hashes.json"
LAST_CHECK_FILE = DATA_DIR / "last_check.json"
FULL_DOCS_FILE = DOCS_DIR / "coinglass_api_v4_docs.md"
LLMS_SNAPSHOT_FILE = DATA_DIR / "llms.txt"
DEFAULT_USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/125.0 Safari/537.36"
)

for directory in (DATA_DIR, DOCS_DIR, LOGS_DIR):
    directory.mkdir(parents=True, exist_ok=True)

LOG_FORMAT = '%(asctime)s - %(levelname)s - %(message)s'
LOG_MAX_BYTES = 10 * 1024 * 1024
LOG_BACKUP_COUNT = 5


def create_log_file_handler(
    log_file: Path = LOGS_DIR / "monitor.log",
    max_bytes: int = LOG_MAX_BYTES,
    backup_count: int = LOG_BACKUP_COUNT,
) -> RotatingFileHandler:
    """创建带大小轮转的日志文件处理器，防止 monitor.log 无限膨胀"""
    log_file.parent.mkdir(parents=True, exist_ok=True)
    handler = RotatingFileHandler(
        log_file,
        maxBytes=max_bytes,
        backupCount=backup_count,
        encoding="utf-8",
    )
    handler.setFormatter(logging.Formatter(LOG_FORMAT))
    return handler


def _configure_logging() -> RotatingFileHandler:
    file_handler = create_log_file_handler()
    root_logger = logging.getLogger()
    if not root_logger.handlers:
        logging.basicConfig(
            level=logging.INFO,
            format=LOG_FORMAT,
            handlers=[file_handler, logging.StreamHandler()],
        )
    else:
        target_path = str((LOGS_DIR / "monitor.log").resolve())
        has_rotating = False
        for existing in list(root_logger.handlers):
            if isinstance(existing, RotatingFileHandler) and getattr(existing, "baseFilename", None) == target_path:
                has_rotating = True
            elif (
                isinstance(existing, logging.FileHandler)
                and not isinstance(existing, RotatingFileHandler)
                and getattr(existing, "baseFilename", None) == target_path
            ):
                root_logger.removeHandler(existing)
                existing.close()
        if not has_rotating:
            root_logger.addHandler(file_handler)
        if root_logger.level == logging.NOTSET:
            root_logger.setLevel(logging.INFO)
    return file_handler


LOG_FILE_HANDLER = _configure_logging()
logger = logging.getLogger(__name__)

_CONFIG_CACHE: dict[str, object] = {"key": None, "config": None}


def clear_config_cache():
    """清空内存中的配置文件缓存"""
    _CONFIG_CACHE["key"] = None
    _CONFIG_CACHE["config"] = None


def load_config(reload: bool = False) -> dict:
    """加载配置文件（基于路径与 mtime 缓存，避免单轮检查重复读取磁盘）"""
    if not CONFIG_FILE.exists():
        logger.error(
            "Missing config.json. Copy config.json.example to config.json "
            "and set discord_webhook."
        )
        sys.exit(1)

    stat = CONFIG_FILE.stat()
    cache_key = (str(CONFIG_FILE.resolve()), stat.st_mtime_ns, stat.st_size)
    if not reload and _CONFIG_CACHE["key"] == cache_key and _CONFIG_CACHE["config"] is not None:
        return copy.deepcopy(_CONFIG_CACHE["config"])  # type: ignore[arg-type]

    with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
        config = json.load(f)

    required_keys = ["discord_webhook", "base_url"]
    missing_keys = [key for key in required_keys if not config.get(key)]
    if missing_keys:
        logger.error(f"Missing required config keys: {', '.join(missing_keys)}")
        sys.exit(1)

    config.setdefault("check_interval_hours", 24)
    config.setdefault("notify_on", ["new_endpoint", "removed_endpoint", "content_change"])
    config.setdefault("llms_path", "/llms.txt")
    config.setdefault("min_endpoint_count", 100)
    config.setdefault("min_endpoint_ratio", 0.6)
    config.setdefault("max_endpoint_growth_ratio", 1.6)
    config.setdefault("max_structure_change_ratio", 0.5)
    config.setdefault("max_content_failure_count", 0)
    config.setdefault("max_content_failure_ratio", 0.0)
    config.setdefault("max_workers", 8)
    config.setdefault("attach_full_docs_on_change", True)
    config.setdefault("max_attachment_bytes", 10 * 1024 * 1024)
    config.setdefault("request_timeout_seconds", 30)
    config.setdefault("request_retries", 3)
    config.setdefault("request_retry_delay_seconds", 2)
    config.setdefault("request_backoff_factor", 2)
    config.setdefault("git_autocommit", False)
    config.setdefault("git_push", True)
    config.setdefault("git_timeout_seconds", 120)

    _CONFIG_CACHE["key"] = cache_key
    _CONFIG_CACHE["config"] = copy.deepcopy(config)
    return config


def load_json(filepath: Path) -> Optional[dict]:
    """加载 JSON 文件"""
    if filepath.exists():
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    return None


def save_json(filepath: Path, data: dict):
    """保存 JSON 文件"""
    write_text_atomic(filepath, json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def write_text_atomic(filepath: Path, content: str):
    """原子写入文本文件，避免进程中断留下半截文件"""
    filepath.parent.mkdir(parents=True, exist_ok=True)
    temp_file = filepath.with_name(f".{filepath.name}.{uuid.uuid4().hex}.tmp")
    try:
        with open(temp_file, 'w', encoding='utf-8') as f:
            f.write(content)
        temp_file.replace(filepath)
    except Exception:
        temp_file.unlink(missing_ok=True)
        raise


def write_bytes_atomic(filepath: Path, data: bytes):
    """原子写入二进制内容，用于回滚恢复"""
    filepath.parent.mkdir(parents=True, exist_ok=True)
    temp_file = filepath.with_name(f".{filepath.name}.{uuid.uuid4().hex}.tmp")
    try:
        with open(temp_file, 'wb') as f:
            f.write(data)
        temp_file.replace(filepath)
    except Exception:
        temp_file.unlink(missing_ok=True)
        raise


def dated_full_docs_file(generated_at: Optional[datetime] = None) -> Path:
    """生成日期开头的完整文档归档文件名，用于 Discord 附件留档"""
    generated_at = generated_at or datetime.now(timezone.utc)
    timestamp = generated_at.strftime("%Y-%m-%d_%H%M%S_UTC")
    return DOCS_DIR / f"{timestamp}_coinglass_api_v4_docs.md"


TRANSIENT_HTTP_STATUSES = frozenset({408, 425, 429, 500, 502, 503, 504})
NETWORK_ERRORS = (URLError, TimeoutError, OSError, HTTPException, UnicodeDecodeError)
MAX_RETRY_AFTER_SECONDS = 60.0


def _read_http_error_body(err: HTTPError) -> bytes:
    """Safely read and close an HTTPError stream without raising secondary errors."""
    body = b""
    try:
        raw = err.read()
        if isinstance(raw, bytes):
            body = raw
    except Exception:
        body = b""
    finally:
        try:
            err.close()
        except Exception:
            pass
    return body


def _parse_retry_after(
    headers,
    body_bytes: bytes = b"",
    default_delay: float = 2.0,
    max_delay: float = MAX_RETRY_AFTER_SECONDS,
) -> float:
    """Parse HTTP Retry-After header (seconds or HTTP-date) or JSON retry_after body."""
    if headers is not None:
        raw_header = headers.get("Retry-After") or headers.get("X-RateLimit-Reset-After")
        if raw_header:
            text = str(raw_header).strip()
            try:
                parsed = float(text)
                if math.isfinite(parsed) and parsed >= 0:
                    return min(parsed, max_delay)
            except ValueError:
                try:
                    retry_dt = parsedate_to_datetime(text)
                    if retry_dt.tzinfo is None:
                        retry_dt = retry_dt.replace(tzinfo=timezone.utc)
                    delta = (retry_dt - datetime.now(timezone.utc)).total_seconds()
                    return min(max(0.0, delta), max_delay)
                except (TypeError, ValueError, OverflowError):
                    pass

    if body_bytes:
        try:
            payload = json.loads(body_bytes.decode("utf-8", errors="ignore"))
            if isinstance(payload, dict) and "retry_after" in payload:
                parsed = float(payload["retry_after"])
                if math.isfinite(parsed) and parsed >= 0:
                    return min(parsed, max_delay)
        except (TypeError, ValueError, json.JSONDecodeError):
            pass

    return max(0.0, float(default_delay))


def fetch_url(
    url: str,
    timeout: int = 30,
    accept: str = "text/html,text/plain,*/*",
    retries: Optional[int] = None,
    retry_delay: Optional[float] = None,
    backoff_factor: Optional[float] = None,
    config: Optional[dict] = None,
) -> Optional[str]:
    """获取 URL 内容"""
    config = load_config() if config is None else config
    timeout = int(config.get("request_timeout_seconds", timeout))
    retries = max(0, int(config.get("request_retries", 3) if retries is None else retries))
    retry_delay = float(config.get("request_retry_delay_seconds", 2) if retry_delay is None else retry_delay)
    backoff_factor = float(config.get("request_backoff_factor", 2) if backoff_factor is None else backoff_factor)
    attempts = max(1, retries + 1)
    last_error = None

    for attempt in range(1, attempts + 1):
        try:
            req = Request(
                url,
                headers={
                    'User-Agent': DEFAULT_USER_AGENT,
                    'Accept': accept,
                    'Accept-Language': 'en-US,en;q=0.9'
                }
            )
            with urlopen(req, timeout=timeout) as response:
                return response.read().decode('utf-8')
        except HTTPError as e:
            last_error = e
            body = _read_http_error_body(e)
            should_retry = e.code in TRANSIENT_HTTP_STATUSES and attempt < attempts
            if not should_retry:
                logger.error(f"Failed to fetch {url}: HTTP {e.code} {e.reason}")
                return None

            delay = _parse_retry_after(e.headers, body, default_delay=retry_delay)
            logger.warning(f"Fetch failed for {url}: HTTP {e.code}; retrying in {delay:g}s ({attempt}/{retries})")
            time.sleep(delay)
            retry_delay *= backoff_factor
        except NETWORK_ERRORS as e:
            last_error = e
            if attempt >= attempts:
                break
            logger.warning(f"Fetch failed for {url}: {e}; retrying in {retry_delay:g}s ({attempt}/{retries})")
            time.sleep(retry_delay)
            retry_delay *= backoff_factor

    logger.error(f"Failed to fetch {url} after {attempts} attempts: {last_error}")
    return None


def normalize_reference_href(href: str, base_url: str = "") -> Optional[str]:
    """标准化 reference URL，统一去掉域名、查询参数、fragment 和 .md 后缀"""
    if not href:
        return None

    href = href.strip()
    if base_url and href.startswith(base_url):
        href = href[len(base_url):]

    href = href.split('#', 1)[0].split('?', 1)[0].rstrip('.,;:')

    if href.endswith('.md'):
        href = href[:-3]

    if href.startswith('/reference/') and href != '/reference':
        return href

    return None


def fetch_nav_urls_llms(save_snapshot: bool = True, config: Optional[dict] = None) -> list[str]:
    """从 ReadMe 生成的 llms.txt 获取完整 reference Markdown 链接"""
    config = load_config() if config is None else config
    base_url = config['base_url'].rstrip('/')
    llms_path = config.get('llms_path', '/llms.txt')
    llms_url = f"{base_url}{llms_path}"

    logger.info(f"Fetching navigation URLs from llms.txt: {llms_url}")
    content = fetch_url(llms_url, accept="text/plain,*/*", config=config)
    if not content:
        return []

    patterns = [
        rf'{re.escape(base_url)}(/reference/[^)\s]+?\.md)',
        r'https?://[^)\s]+(/reference/[^)\s]+?\.md)',
        r'(?<!\w)(/reference/[^)\s]+?\.md)'
    ]

    urls = []
    for pattern in patterns:
        for match in re.findall(pattern, content):
            href = normalize_reference_href(match, base_url)
            if href and href not in urls:
                urls.append(href)

    logger.info(f"llms.txt method found {len(urls)} URLs")
    if save_snapshot and urls:
        write_text_atomic(LLMS_SNAPSHOT_FILE, content)

    return urls


def fetch_nav_urls_html(config: Optional[dict] = None) -> list[str]:
    """从静态 HTML 获取导航 URL（快速但可能不完整）"""
    config = load_config() if config is None else config
    base_url = config['base_url'].rstrip('/')
    html = fetch_url(f"{base_url}/reference", config=config)

    if not html:
        return []

    patterns = [
        r'href="(/reference/[^"#?]+)',
        r'"(/reference/[^"#?]+)"'
    ]

    urls = []
    for pattern in patterns:
        for match in re.findall(pattern, html):
            href = normalize_reference_href(match, base_url)
            if href and href not in urls:
                urls.append(href)

    return urls


def _close_agent_browser():
    """Best-effort cleanup for agent-browser without raising if binary is missing."""
    try:
        subprocess.run(['agent-browser', 'close'], capture_output=True, timeout=10)
    except Exception:
        pass


def fetch_nav_urls_browser(config: Optional[dict] = None) -> list[str]:
    """使用 agent-browser 获取导航 URL（完整但较慢）"""
    config = load_config() if config is None else config
    base_url = config['base_url']
    start_url = f"{base_url}/reference/getting-started-with-your-api"

    logger.info("Using agent-browser to fetch navigation URLs...")
    browser_opened = False

    try:
        # 打开页面
        result = subprocess.run(
            ['agent-browser', 'open', start_url],
            capture_output=True, text=True, timeout=60
        )
        if result.returncode != 0:
            logger.error(f"agent-browser open failed: {result.stderr}")
            return []
        browser_opened = True

        # 等待页面加载
        time.sleep(2)

        # 点击所有 "Show subpages" 按钮展开折叠的导航
        for _ in range(10):  # 最多尝试 10 轮
            # 获取当前快照
            result = subprocess.run(
                ['agent-browser', 'snapshot', '-i'],
                capture_output=True, text=True, timeout=30
            )

            # 查找 "Show subpages" 按钮
            show_buttons = re.findall(r'@(e\d+)\s+"Show subpages"', result.stdout)
            if not show_buttons:
                break

            # 点击第一个按钮
            subprocess.run(
                ['agent-browser', 'click', f'@{show_buttons[0]}'],
                capture_output=True, text=True, timeout=10
            )
            time.sleep(0.5)

        # 使用 JavaScript 提取所有 /reference/ 链接（返回 JSON 数组）
        js_code = '''JSON.stringify(
            Array.from(document.querySelectorAll('a[href*="/reference/"]'))
                .map(a => a.getAttribute('href'))
                .filter(h => h && h.startsWith('/reference/') && h !== '/reference')
                .filter((v, i, a) => a.indexOf(v) === i)
        )'''
        result = subprocess.run(
            ['agent-browser', 'eval', js_code],
            capture_output=True, text=True, timeout=30
        )

        _close_agent_browser()
        browser_opened = False

        if result.returncode != 0:
            logger.error(f"agent-browser eval failed: {result.stderr}")
            return []

        # 解析输出：agent-browser 返回的是 JSON 字符串（外层有引号）
        output = result.stdout.strip()
        # 查找包含 JSON 数组的行（以引号包裹）
        for line in output.split('\n'):
            line = line.strip()
            if line.startswith('"[') and line.endswith(']"'):
                try:
                    # 先解析外层引号，得到 JSON 数组字符串
                    json_str = json.loads(line)
                    # 再解析 JSON 数组
                    urls = json.loads(json_str)
                    logger.info(f"agent-browser found {len(urls)} URLs")
                    return urls
                except json.JSONDecodeError:
                    continue

        logger.error("Failed to parse agent-browser output")
        return []

    except subprocess.TimeoutExpired:
        logger.error("agent-browser timed out")
        if browser_opened:
            _close_agent_browser()
        return []
    except Exception as e:
        logger.error(f"agent-browser error: {e}")
        if browser_opened:
            _close_agent_browser()
        return []


def fetch_nav_urls(
    max_retries: int = 3,
    save_llms_snapshot: bool = True,
    config: Optional[dict] = None,
) -> list[str]:
    """
    获取所有导航 URL

    策略：
    1. 优先使用 llms.txt，一次请求即可拿到完整 Markdown reference 列表
    2. llms.txt 失败时，使用 HTML 方式，带重试机制
    3. 如果 HTML 方式完全失败，自动回退到 agent-browser
    """
    config = load_config() if config is None else config

    # 方法1: llms.txt
    llms_urls = fetch_nav_urls_llms(save_snapshot=save_llms_snapshot, config=config)
    if llms_urls:
        return llms_urls

    logger.warning("llms.txt method failed, falling back to HTML...")

    # 方法2: 静态 HTML（带重试）
    for attempt in range(max_retries):
        logger.info(f"Fetching navigation URLs from HTML (attempt {attempt + 1}/{max_retries})...")
        html_urls = fetch_nav_urls_html(config=config)

        if html_urls:
            logger.info(f"HTML method found {len(html_urls)} URLs")
            return html_urls

        if attempt < max_retries - 1:
            logger.warning(f"HTML method failed, retrying in 5 seconds...")
            time.sleep(5)

    # 方法3: agent-browser 回退（当 HTML 完全失败时）
    logger.warning("HTML method failed after all retries, falling back to agent-browser...")
    browser_urls = fetch_nav_urls_browser(config=config)

    if browser_urls:
        logger.info(f"agent-browser found {len(browser_urls)} URLs")
        return browser_urls

    logger.error("Both HTML and browser methods failed")
    return []


def compute_content_md5(content: str) -> str:
    """对统一换行符并去除行尾空白后的内容计算 MD5"""
    normalized = strip_trailing_whitespace(content)
    return hashlib.md5(normalized.encode('utf-8')).hexdigest()


def fetch_content_md5(href: str, config: Optional[dict] = None) -> Optional[tuple[str, str]]:
    """获取端点内容的标准化 MD5 哈希和原始内容"""
    config = load_config() if config is None else config
    base_url = config['base_url'].rstrip('/')
    url = f"{base_url}{href}.md"
    try:
        content = fetch_url(url, accept="text/markdown,text/plain,*/*", config=config)
    except (HTTPError, *NETWORK_ERRORS) as e:
        logger.error(f"Failed to fetch content for {href}: {e}")
        return None

    if not content:
        return None

    # 检查是否为重定向页面
    if content.startswith("Found. Redirecting") or content.startswith("Moved Permanently"):
        return None

    # 检查是否为 HTML 页面（分类页面会返回完整 HTML）
    if content.startswith("<!DOCTYPE") or content.startswith("<html"):
        return None

    md5 = compute_content_md5(content)
    return md5, content


def fetch_all_content_hashes(current_urls: list[str], config: dict) -> tuple[dict, dict, list[str]]:
    """并发获取所有端点内容哈希和内容缓存"""
    current_hashes = {}
    content_cache = {}
    failed_urls = []
    max_workers = max(1, int(config.get("max_workers", 8)))

    def fetch_one(href: str):
        result = fetch_content_md5(href, config=config)
        return href, result

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_href = {executor.submit(fetch_one, href): href for href in current_urls}

        for i, future in enumerate(as_completed(future_to_href), start=1):
            href = future_to_href[future]
            try:
                result = future.result()
            except Exception as e:
                logger.error(f"Failed to process {href}: {e}")
                result = (href, None)

            href, content_result = result
            if content_result:
                md5, content = content_result
                raw_md5 = hashlib.md5(content.encode('utf-8')).hexdigest()
                current_hashes[href] = {
                    "md5": md5,
                    "raw_md5": raw_md5,
                    "normalized": True,
                    "last_checked": datetime.now(timezone.utc).isoformat()
                }
                content_cache[href] = {
                    "md5": md5,
                    "content": content
                }
            else:
                failed_urls.append(href)

            if i % 20 == 0 or i == len(current_urls):
                logger.info(f"Progress: {i}/{len(current_urls)}")

    ordered_hashes = {href: current_hashes[href] for href in current_urls if href in current_hashes}
    ordered_content = {href: content_cache[href] for href in current_urls if href in content_cache}
    return ordered_hashes, ordered_content, failed_urls


def compare_nav_structure(old_urls: list[str], new_urls: list[str]) -> dict:
    """比较导航结构，检测新增和删除的端点"""
    old_set = set(old_urls)
    new_set = set(new_urls)

    added = new_set - old_set
    removed = old_set - new_set

    return {
        "added": sorted(list(added)),
        "removed": sorted(list(removed))
    }


def _legacy_adjust_heading_level(content: str, base_level: int = 4) -> str:
    """Legacy pre-fence heading adjustment used only to match existing baseline docs."""
    if not content:
        return content
    result = []
    found_first_h1 = False
    for line in content.split("\n"):
        match = re.match(r"^(#{1,6})\s+(.+)", line)
        if match:
            original_level = len(match.group(1))
            if not found_first_h1 and original_level == 1:
                found_first_h1 = True
                new_level = base_level
            elif original_level == 1:
                new_level = base_level + 1
            else:
                new_level = base_level + original_level
            result.append(f"{'#' * min(new_level, 6)} {match.group(2)}")
        else:
            result.append(line)
    return "\n".join(result)


def _matches_previous_full_docs(content: str, previous_full_docs: str) -> bool:
    """Check whether normalized endpoint content already exists verbatim in previous FULL_DOCS_FILE."""
    if not previous_full_docs or not content:
        return False
    cleaned = strip_trailing_whitespace(content)
    for rendered in (
        adjust_heading_level(cleaned, base_level=4),
        _legacy_adjust_heading_level(cleaned, base_level=4),
    ):
        if f"\n{rendered}\n\n---\n\n" in previous_full_docs:
            return True
    return False


def compare_content_hashes(
    old_hashes: dict,
    new_hashes: dict,
    content_cache: Optional[dict] = None,
    previous_full_docs: Optional[str] = None,
) -> list[str]:
    """比较内容哈希，兼容历史 raw MD5 基准并忽略行尾空白或 CRLF 抖动"""
    changed = []

    for href, new_data in new_hashes.items():
        if href not in old_hashes:
            continue
        old_data = old_hashes[href]
        old_md5 = old_data.get('md5')
        new_md5 = new_data.get('md5')

        if old_data.get('normalized'):
            if old_md5 != new_md5:
                changed.append(href)
            continue

        # Legacy unnormalized baseline: accept match against normalized MD5, raw MD5,
        # or already-rendered normalized section inside previous FULL_DOCS_FILE.
        new_raw_md5 = new_data.get('raw_md5')
        if old_md5 == new_md5 or (new_raw_md5 is not None and old_md5 == new_raw_md5):
            continue

        cached_content = (content_cache or {}).get(href, {}).get('content')
        if cached_content and previous_full_docs and _matches_previous_full_docs(cached_content, previous_full_docs):
            continue

        changed.append(href)

    return sorted(changed)


NOTIFY_EVENT_TO_CHANGE_KEY = {
    "new_endpoint": "added",
    "added": "added",
    "removed_endpoint": "removed",
    "removed": "removed",
    "content_change": "content_changed",
    "content_changed": "content_changed",
}


def filter_changes_for_notification(changes: dict, config: dict) -> dict:
    """按 notify_on 配置过滤需要触发 Discord 通知的变更类型"""
    raw_notify_on = config.get("notify_on")
    if raw_notify_on is None:
        enabled_keys = {"added", "removed", "content_changed"}
    else:
        enabled_keys = set()
        for entry in raw_notify_on:
            mapped = NOTIFY_EVENT_TO_CHANGE_KEY.get(str(entry).strip())
            if mapped:
                enabled_keys.add(mapped)
            else:
                logger.warning(f"Unknown notify_on event ignored: {entry!r}")

    return {
        "added": list(changes.get("added", [])) if "added" in enabled_keys else [],
        "removed": list(changes.get("removed", [])) if "removed" in enabled_keys else [],
        "content_changed": list(changes.get("content_changed", [])) if "content_changed" in enabled_keys else [],
    }


def low_endpoint_count_reason(current_count: int, old_nav: Optional[dict], config: dict) -> Optional[str]:
    """判断本次抓取数量是否异常偏低，避免误更新基准数据"""
    min_count = int(config.get("min_endpoint_count", 100))
    min_ratio = float(config.get("min_endpoint_ratio", 0.6))
    max_growth_ratio = float(config.get("max_endpoint_growth_ratio", 1.6))
    old_count = len(old_nav.get('urls', [])) if old_nav else 0

    if current_count < min_count:
        return f"valid endpoint count {current_count} is below min_endpoint_count {min_count}"

    if old_count and current_count < old_count * min_ratio:
        return (
            f"valid endpoint count {current_count} is below "
            f"{min_ratio:.0%} of previous baseline {old_count}"
        )

    if old_count and current_count > old_count * max_growth_ratio:
        return (
            f"valid endpoint count {current_count} is above "
            f"{max_growth_ratio:.0%} of previous baseline {old_count}"
        )

    return None


def structure_change_reason(old_urls: list[str], new_urls: list[str], config: dict) -> Optional[str]:
    """判断新增/删除总量是否异常偏大，避免站点索引异常污染基准"""
    if not old_urls:
        return None

    changes = compare_nav_structure(old_urls, new_urls)
    change_count = len(changes["added"]) + len(changes["removed"])
    change_ratio = change_count / len(old_urls)
    max_ratio = float(config.get("max_structure_change_ratio", 0.5))

    if change_ratio > max_ratio:
        return (
            f"structure change count {change_count} exceeds "
            f"{max_ratio:.0%} of previous baseline {len(old_urls)} "
            f"(added={len(changes['added'])}, removed={len(changes['removed'])})"
        )

    return None


def content_failure_reason(failed_urls: list[str], total_urls: int, config: dict) -> Optional[str]:
    """判断内容抓取失败数量是否超过安全阈值"""
    if not failed_urls:
        return None

    max_failures = int(config.get("max_content_failure_count", 0))
    max_ratio = float(config.get("max_content_failure_ratio", 0.0))
    failure_ratio = len(failed_urls) / total_urls if total_urls else 1

    if len(failed_urls) > max_failures or failure_ratio > max_ratio:
        return (
            f"content fetch failures {len(failed_urls)}/{total_urls} exceed limits "
            f"(max_count={max_failures}, max_ratio={max_ratio:.0%})"
        )

    return None


def send_alert_notification(title: str, description: str, fields: list[dict], config: dict) -> bool:
    """发送监控异常告警，不更新基准时使用"""
    webhook_url = config['discord_webhook']
    embed = {
        "title": title,
        "color": 15158332,
        "description": description,
        "fields": fields,
        "footer": {"text": "CoinGlass Doc Monitor"},
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    try:
        status = post_discord_payload(webhook_url, {"embeds": [embed]}, config=config)
        if status in [200, 204]:
            logger.info("Discord alert sent successfully")
            return True
        logger.error(f"Discord alert failed: {status}")
    except (HTTPError, *NETWORK_ERRORS) as e:
        logger.error(f"Failed to send Discord alert: {e}")

    return False


def abort_check(reason: str, config: dict, dry_run: bool, fields: Optional[list[dict]] = None):
    """中止检查并按需发送 Discord 告警"""
    logger.error(f"Aborting check: {reason}")
    logger.error("Baseline data was not updated")

    if dry_run:
        logger.info("Dry run: not sending Discord alert")
        return

    alert_fields = list(fields) if fields else []
    alert_fields.append({
        "name": "保护动作",
        "value": "已中止本次检查，未更新 data/ 或完整文档基准。",
        "inline": False
    })
    send_alert_notification(
        "🚨 CoinGlass Doc Monitor 异常",
        reason,
        alert_fields,
        config
    )


def send_heartbeat_notification(endpoint_count: int, config: dict):
    """发送心跳通知（无变化时）"""
    webhook_url = config['discord_webhook']

    embed = {
        "title": "💚 Doc Monitor Heartbeat",
        "color": 3066993,  # 绿色
        "description": f"检查完成，无变化 | 端点数: {endpoint_count}",
        "footer": {"text": "CoinGlass Doc Monitor"},
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    try:
        status = post_discord_payload(webhook_url, {"embeds": [embed]}, config=config)
        if status in [200, 204]:
            logger.info("Heartbeat notification sent")
            return True
        logger.error(f"Heartbeat notification failed: {status}")
    except (HTTPError, *NETWORK_ERRORS) as e:
        logger.error(f"Failed to send heartbeat notification: {e}")

    return False


def post_discord_payload(
    webhook_url: str,
    payload: dict,
    attachment_path: Optional[Path] = None,
    config: Optional[dict] = None,
    timeout: Optional[int] = None,
    retries: Optional[int] = None,
    retry_delay: Optional[float] = None,
    backoff_factor: Optional[float] = None,
) -> Optional[int]:
    """发送 Discord webhook，支持附件上传、429 Retry-After 和瞬时错误退避重试"""
    cfg = config or {}
    base_timeout = int(cfg.get("request_timeout_seconds", 30))
    effective_timeout = (
        int(timeout)
        if timeout is not None
        else (max(60, base_timeout) if attachment_path is not None else base_timeout)
    )
    max_retries = max(0, int(cfg.get("request_retries", 3) if retries is None else retries))
    current_delay = float(cfg.get("request_retry_delay_seconds", 2) if retry_delay is None else retry_delay)
    backoff = float(cfg.get("request_backoff_factor", 2) if backoff_factor is None else backoff_factor)
    attempts = max(1, max_retries + 1)

    if attachment_path is None:
        request_body = json.dumps(payload).encode('utf-8')
        content_type = 'application/json'
    else:
        boundary = f"----CoinGlassDocMonitor{uuid.uuid4().hex}"
        payload_json = json.dumps(payload, ensure_ascii=False).encode('utf-8')
        filename = attachment_path.name
        file_bytes = attachment_path.read_bytes()

        parts = [
            f"--{boundary}\r\n".encode('utf-8'),
            b'Content-Disposition: form-data; name="payload_json"\r\n',
            b"Content-Type: application/json\r\n\r\n",
            payload_json,
            b"\r\n",
            f"--{boundary}\r\n".encode('utf-8'),
            f'Content-Disposition: form-data; name="files[0]"; filename="{filename}"\r\n'.encode('utf-8'),
            b"Content-Type: text/markdown\r\n\r\n",
            file_bytes,
            b"\r\n",
            f"--{boundary}--\r\n".encode('utf-8')
        ]
        request_body = b''.join(parts)
        content_type = f'multipart/form-data; boundary={boundary}'

    last_error = None
    for attempt in range(1, attempts + 1):
        try:
            req = Request(
                webhook_url,
                data=request_body,
                headers={
                    'Content-Type': content_type,
                    'User-Agent': 'CoinGlass-Doc-Monitor/1.0'
                },
                method='POST'
            )
            with urlopen(req, timeout=effective_timeout) as response:
                return getattr(response, "status", None) or response.getcode()
        except HTTPError as e:
            last_error = e
            body = _read_http_error_body(e)
            if e.code in TRANSIENT_HTTP_STATUSES and attempt < attempts:
                delay = _parse_retry_after(e.headers, body, default_delay=current_delay)
                logger.warning(
                    f"Discord webhook HTTP {e.code}; retrying in {delay:g}s ({attempt}/{max_retries})"
                )
                time.sleep(delay)
                current_delay *= backoff
                continue
            logger.error(f"Discord webhook failed: HTTP {e.code} {e.reason}")
            return e.code
        except NETWORK_ERRORS as e:
            last_error = e
            if attempt < attempts:
                logger.warning(
                    f"Discord webhook error: {e}; retrying in {current_delay:g}s ({attempt}/{max_retries})"
                )
                time.sleep(current_delay)
                current_delay *= backoff
                continue
            break

    logger.error(f"Discord webhook failed after {attempts} attempts: {last_error}")
    return None


def send_discord_notification(changes: dict, config: dict, attachment_path: Optional[Path] = None):
    """发送 Discord Embedded Message 通知"""
    webhook_url = config['discord_webhook']

    added = changes.get('added', [])
    removed = changes.get('removed', [])
    content_changed = changes.get('content_changed', [])
    attachment_to_send = None

    if config.get("attach_full_docs_on_change", True) and attachment_path:
        attachment_path = Path(attachment_path)
        max_attachment_bytes = int(config.get("max_attachment_bytes", 10 * 1024 * 1024))
        if not attachment_path.exists():
            logger.warning(f"Attachment not found: {attachment_path}")
        elif attachment_path.stat().st_size > max_attachment_bytes:
            logger.warning(
                f"Attachment skipped: {attachment_path} is "
                f"{attachment_path.stat().st_size} bytes, limit is {max_attachment_bytes}"
            )
        else:
            attachment_to_send = attachment_path

    # 构建 embed
    fields = []

    # 摘要
    summary = f"+{len(added)} 新增 | -{len(removed)} 删除 | ~{len(content_changed)} 更新"
    fields.append({
        "name": "📊 变动摘要",
        "value": summary,
        "inline": False
    })

    # 新增端点
    if added:
        value = "\n".join([f"• `{url}`" for url in added[:10]])
        if len(added) > 10:
            value += f"\n... 及其他 {len(added) - 10} 个"
        fields.append({
            "name": "➕ 新增端点",
            "value": value,
            "inline": False
        })

    # 删除端点
    if removed:
        value = "\n".join([f"• `{url}`" for url in removed[:10]])
        if len(removed) > 10:
            value += f"\n... 及其他 {len(removed) - 10} 个"
        fields.append({
            "name": "➖ 删除端点",
            "value": value,
            "inline": False
        })

    # 内容变动
    if content_changed:
        value = "\n".join([f"• `{url}`" for url in content_changed[:10]])
        if len(content_changed) > 10:
            value += f"\n... 及其他 {len(content_changed) - 10} 个"
        fields.append({
            "name": "📝 内容变动",
            "value": value,
            "inline": False
        })

    if attachment_to_send:
        fields.append({
            "name": "📎 完整文档",
            "value": f"`{attachment_to_send.name}`",
            "inline": False
        })

    embed = {
        "title": "🔔 CoinGlass API 文档更新",
        "color": 5814783,  # 蓝色
        "fields": fields,
        "footer": {"text": "CoinGlass Doc Monitor"},
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    payload = {"embeds": [embed]}
    if attachment_to_send:
        payload["attachments"] = [{
            "id": 0,
            "filename": attachment_to_send.name,
            "description": "Latest CoinGlass API V4 complete documentation"
        }]

    try:
        status = post_discord_payload(webhook_url, payload, attachment_to_send, config=config)
        if status in [200, 204]:
            if attachment_to_send:
                logger.info("Discord notification sent successfully with attachment")
            else:
                logger.info("Discord notification sent successfully")
            return True
        else:
            logger.error(f"Discord notification failed: {status}")
    except (HTTPError, *NETWORK_ERRORS) as e:
        logger.error(f"Failed to send Discord notification: {e}")

    return False


_OPEN_FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


def _iter_markdown_lines_with_fence_state(content: str):
    """Yield (line, in_fenced_code_block) following CommonMark §4.5 fence rules."""
    open_fence_char: Optional[str] = None
    open_fence_len: int = 0

    for line in content.split("\n"):
        stripped_cr = line[:-1] if line.endswith("\r") else line

        if open_fence_char is None:
            match = _OPEN_FENCE_RE.match(stripped_cr)
            if match:
                fence_seq, info_string = match.group(1), match.group(2)
                fence_char = fence_seq[0]
                if not (fence_char == "`" and "`" in info_string):
                    open_fence_char = fence_char
                    open_fence_len = len(fence_seq)
                    yield line, True
                    continue
            yield line, False
        else:
            close_pattern = rf"^ {{0,3}}{re.escape(open_fence_char)}{{{open_fence_len},}}[ \t]*$"
            if re.match(close_pattern, stripped_cr):
                open_fence_char = None
                open_fence_len = 0
            yield line, True


def extract_title(content: str) -> str:
    """从 Markdown 内容中提取第一个非代码块内的 # 标题"""
    for line, in_fence in _iter_markdown_lines_with_fence_state(content):
        if in_fence:
            continue
        stripped = line[:-1] if line.endswith("\r") else line
        if stripped.startswith('# '):
            return stripped[2:].strip()
    return "Untitled"


def adjust_heading_level(content: str, base_level: int = 4) -> str:
    """
    调整 Markdown 标题级别（跳过 CommonMark 围栏代码块内容）
    - 第一个 # 标题转换为 base_level (####)
    - 后续的 # 标题都比 base_level 低一级 (#####)
    - 其他标题相应调整
    """
    if not content:
        return content

    result = []
    found_first_h1 = False

    for line, in_fence in _iter_markdown_lines_with_fence_state(content):
        if in_fence:
            result.append(line)
            continue

        trailing_cr = "\r" if line.endswith("\r") else ""
        core_line = line[:-1] if trailing_cr else line
        match = re.match(r'^(#{1,6})\s+(.+)', core_line)
        if match:
            original_hashes = match.group(1)
            title_text = match.group(2)
            original_level = len(original_hashes)

            if not found_first_h1 and original_level == 1:
                found_first_h1 = True
                new_level = base_level
            else:
                if original_level == 1:
                    new_level = base_level + 1
                else:
                    new_level = base_level + original_level

            new_level = min(new_level, 6)
            new_hashes = '#' * new_level
            result.append(f"{new_hashes} {title_text}{trailing_cr}")
        else:
            result.append(line)

    return '\n'.join(result)


def strip_trailing_whitespace(content: str) -> str:
    """统一换行符并清理每行末尾空白字符，避免无意义空白抖动污染哈希与仓库 diff"""
    normalized = content.replace('\r\n', '\n').replace('\r', '\n')
    return '\n'.join(line.rstrip() for line in normalized.split('\n'))


def generate_full_docs(
    nav_structure: dict,
    content_cache: dict,
    generated_at: Optional[datetime] = None,
) -> str:
    """生成完整文档（带目录和标题层级调整）"""
    generated_ts = (generated_at or datetime.now(timezone.utc)).astimezone(timezone.utc)
    # 提取所有端点的标题用于生成目录
    endpoints = []
    for href, data in content_cache.items():
        if 'content' in data:
            title = extract_title(data['content'])
            # 生成锚点 ID（简化版：移除特殊字符）
            anchor = re.sub(r'[^\w\s-]', '', title.lower())
            anchor = re.sub(r'\s+', '-', anchor)
            endpoints.append({
                'href': href,
                'title': title,
                'anchor': anchor,
                'content': data['content']
            })

    # 文档头部
    lines = [
        "# CoinGlass API V4 Complete Documentation\n",
        f"> Source: https://docs.coinglass.com",
        f"> Generated: {generated_ts.strftime('%Y-%m-%d %H:%M:%S UTC')}",
        f"> Total Endpoints: {len(endpoints)}\n",
        "---\n",
        "## Table of Contents\n"
    ]

    # 生成目录
    for ep in endpoints:
        lines.append(f"- [{ep['title']}](#{ep['anchor']})")

    lines.append("\n---\n")

    # 添加每个端点的内容（调整标题层级）
    for ep in endpoints:
        clean_content = strip_trailing_whitespace(ep['content'])
        adjusted_content = adjust_heading_level(clean_content, base_level=4)
        lines.append(adjusted_content)
        lines.append("\n\n---\n\n")

    return '\n'.join(lines)


def _commit_baseline_and_docs(
    full_docs: str,
    dated_docs_file: Path,
    nav_data: dict,
    hashes_data: dict,
):
    """Atomically persist full docs, dated archive, and baseline JSONs with rollback on error."""
    targets = (FULL_DOCS_FILE, dated_docs_file, NAV_STRUCTURE_FILE, CONTENT_HASHES_FILE)
    backups: dict[Path, Optional[bytes]] = {
        path: (path.read_bytes() if path.exists() else None) for path in targets
    }
    try:
        write_text_atomic(FULL_DOCS_FILE, full_docs)
        write_text_atomic(dated_docs_file, full_docs)
        save_json(NAV_STRUCTURE_FILE, nav_data)
        save_json(CONTENT_HASHES_FILE, hashes_data)
    except Exception:
        for path, prior_bytes in backups.items():
            try:
                if prior_bytes is None:
                    path.unlink(missing_ok=True)
                else:
                    write_bytes_atomic(path, prior_bytes)
            except Exception as rollback_err:
                logger.error(f"Rollback failed for {path}: {rollback_err}")
        raise


GIT_SYNC_PATHS = ("data", "docs")


def run_git(args: list[str], repo_dir: Path, timeout: int) -> subprocess.CompletedProcess:
    """Run a git command in repo_dir and capture its output."""
    return subprocess.run(
        ["git", *args],
        cwd=repo_dir,
        capture_output=True,
        text=True,
        timeout=timeout,
    )


def _git_checked(args: list[str], repo_dir: Path, timeout: int) -> str:
    result = run_git(args, repo_dir, timeout)
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise RuntimeError(f"git {' '.join(args)} failed: {detail}")
    return result.stdout.strip()


def _resolve_push_target(
    config: dict,
    repo_dir: Path,
    timeout: int,
) -> tuple[str, str, str, bool]:
    """Resolve (remote_name, remote_branch, tracking_ref, set_upstream) for git push.

    Supports standard @{upstream} tracking branches as well as repositories where
    upstream tracking has not been established yet or where git_remote/git_branch
    is explicitly configured.
    """
    cfg_remote = str(config.get("git_remote") or "").strip() or None
    cfg_branch = str(config.get("git_branch") or "").strip() or None
    if cfg_branch and cfg_branch.startswith("refs/heads/"):
        cfg_branch = cfg_branch[len("refs/heads/"):]

    sym = run_git(["symbolic-ref", "--quiet", "--short", "HEAD"], repo_dir, timeout)
    current_branch = sym.stdout.strip() if sym.returncode == 0 and sym.stdout.strip() else None

    branch_remote: Optional[str] = None
    branch_merge: Optional[str] = None
    if current_branch:
        rem_res = run_git(["config", "--get", f"branch.{current_branch}.remote"], repo_dir, timeout)
        if rem_res.returncode == 0 and rem_res.stdout.strip():
            branch_remote = rem_res.stdout.strip()
        merge_res = run_git(["config", "--get", f"branch.{current_branch}.merge"], repo_dir, timeout)
        if merge_res.returncode == 0 and merge_res.stdout.strip():
            raw_merge = merge_res.stdout.strip()
            branch_merge = (
                raw_merge[len("refs/heads/"):]
                if raw_merge.startswith("refs/heads/")
                else raw_merge
            )

    if cfg_remote:
        remote_name = cfg_remote
    elif branch_remote and branch_remote != ".":
        remote_name = branch_remote
    else:
        remotes = [r.strip() for r in _git_checked(["remote"], repo_dir, timeout).splitlines() if r.strip()]
        if "origin" in remotes:
            remote_name = "origin"
        elif len(remotes) == 1:
            remote_name = remotes[0]
        elif not remotes:
            raise RuntimeError("No git remote configured for repository")
        else:
            raise RuntimeError(
                f"Multiple git remotes configured ({', '.join(remotes)}) without branch upstream or git_remote"
            )

    if cfg_branch:
        remote_branch = cfg_branch
    elif not cfg_remote and branch_merge:
        remote_branch = branch_merge
    elif current_branch:
        remote_branch = current_branch
    else:
        raise RuntimeError("Detached HEAD has no target branch; checkout a branch or set git_branch")

    tracking_ref = f"refs/remotes/{remote_name}/{remote_branch}"
    if cfg_remote is None and cfg_branch is None:
        up_res = run_git(["rev-parse", "--symbolic-full-name", "@{upstream}"], repo_dir, timeout)
        if up_res.returncode == 0 and up_res.stdout.strip().startswith("refs/remotes/"):
            tracking_ref = up_res.stdout.strip()

    has_upstream = bool(branch_remote and branch_remote != "." and branch_merge)
    set_upstream = bool(current_branch and not has_upstream and cfg_remote is None and cfg_branch is None)
    return remote_name, remote_branch, tracking_ref, set_upstream


def _count_ahead_commits(
    remote_name: str,
    remote_branch: str,
    tracking_ref: str,
    repo_dir: Path,
    timeout: int,
) -> int:
    """Count local commits on HEAD not yet present on remote_name/remote_branch."""
    ref_exists = (
        run_git(["rev-parse", "--verify", "--quiet", f"{tracking_ref}^{{commit}}"], repo_dir, timeout).returncode == 0
    )
    if ref_exists:
        return int(_git_checked(["rev-list", "--count", f"{tracking_ref}..HEAD"], repo_dir, timeout) or 0)

    ls_remote = _git_checked(["ls-remote", "--heads", remote_name, f"refs/heads/{remote_branch}"], repo_dir, timeout)
    if ls_remote:
        _git_checked(
            ["fetch", "-q", remote_name, f"+refs/heads/{remote_branch}:{tracking_ref}"],
            repo_dir,
            timeout,
        )
        return int(_git_checked(["rev-list", "--count", f"{tracking_ref}..HEAD"], repo_dir, timeout) or 0)

    unpushed = int(
        _git_checked(["rev-list", "--count", "HEAD", "--not", f"--remotes={remote_name}"], repo_dir, timeout) or 0
    )
    return max(1, unpushed)


def _push_ahead_commits(config: dict, repo_dir: Path, timeout: int) -> int:
    """Push any local commits on HEAD ahead of the remote branch.

    Returns the number of commits pushed (0 if HEAD is already synced or unborn).
    """
    _git_checked(["rev-parse", "--git-dir"], repo_dir, timeout)
    if run_git(["rev-parse", "--verify", "--quiet", "HEAD^{commit}"], repo_dir, timeout).returncode != 0:
        return 0

    remote_name, remote_branch, tracking_ref, set_upstream = _resolve_push_target(config, repo_dir, timeout)
    ahead = _count_ahead_commits(remote_name, remote_branch, tracking_ref, repo_dir, timeout)
    if ahead == 0:
        return 0

    refspec = f"HEAD:refs/heads/{remote_branch}"
    push_args = ["push", "-q", *(["-u"] if set_upstream else []), remote_name, refspec]
    push = run_git(push_args, repo_dir, timeout)
    if push.returncode != 0:
        push_detail = (push.stderr or push.stdout).strip()
        fetch = run_git(
            ["fetch", "-q", remote_name, f"+refs/heads/{remote_branch}:{tracking_ref}"],
            repo_dir,
            timeout,
        )
        if fetch.returncode != 0:
            raise RuntimeError(f"git {' '.join(push_args)} failed: {push_detail}")

        is_ancestor = (
            run_git(["merge-base", "--is-ancestor", tracking_ref, "HEAD"], repo_dir, timeout).returncode == 0
        )
        if is_ancestor:
            raise RuntimeError(f"git {' '.join(push_args)} failed: {push_detail}")

        # Upstream moved (for example a code change was merged): merge it, then push again.
        logger.warning(
            f"git push rejected because {remote_name}/{remote_branch} moved, merging upstream: {push_detail}"
        )
        merge = run_git(["merge", "-q", "--no-edit", tracking_ref], repo_dir, timeout)
        if merge.returncode != 0:
            run_git(["merge", "--abort"], repo_dir, timeout)
            raise RuntimeError(
                f"git merge with {remote_name}/{remote_branch} failed: {(merge.stderr or merge.stdout).strip()}"
            )
        _git_checked(push_args, repo_dir, timeout)

    head_sha = _git_checked(["rev-parse", "HEAD"], repo_dir, timeout)
    _git_checked(["update-ref", tracking_ref, head_sha], repo_dir, timeout)
    logger.info(f"Pushed {ahead} monitor commit(s) to {remote_name}/{remote_branch}")
    return ahead


def push_unpushed_commits(config: dict, repo_dir: Optional[Path] = None) -> bool:
    """Push previously committed local backlog commits without creating new commits.

    Used on unchanged check rounds so a transient push failure in an earlier round
    is automatically recovered without staging or committing runtime metadata such
    as data/last_check.json. Preserves git_autocommit and git_push semantics.
    """
    if not config.get("git_autocommit", False) or not config.get("git_push", True):
        logger.info("Skipping git commit/push because no document changes were detected")
        return True

    if repo_dir is None:
        repo_dir = BASE_DIR
    timeout = int(config.get("git_timeout_seconds", 120))
    try:
        pushed = _push_ahead_commits(config, repo_dir, timeout)
        if pushed == 0:
            logger.info("Skipping git commit/push because no document changes or unpushed commits were detected")
        return True
    except (RuntimeError, OSError, ValueError, subprocess.TimeoutExpired) as e:
        logger.error(f"Git sync failed: {e}")
        send_alert_notification(
            "⚠️ CoinGlass Doc Monitor git 同步失败",
            str(e)[:3500],
            [{"name": "repo", "value": str(repo_dir), "inline": False}],
            config,
        )
        return False


def sync_to_git(config: dict, message: str, repo_dir: Optional[Path] = None) -> bool:
    """Commit monitor output under data/ and docs/ and push it upstream.

    Only data/ and docs/ are staged, so code or config edits in the work tree
    are never committed by the monitor. A push that failed earlier is retried
    on subsequent checks because anything ahead of upstream is pushed. Returns
    False (and sends a Discord alert) on failure; never raises.
    """
    if not config.get("git_autocommit", False):
        return True

    if repo_dir is None:
        repo_dir = BASE_DIR
    timeout = int(config.get("git_timeout_seconds", 120))
    try:
        _git_checked(["add", "-A", "--", *GIT_SYNC_PATHS], repo_dir, timeout)
        staged = [
            path for path in _git_checked(
                ["diff", "--cached", "--name-only", "-z", "--", *GIT_SYNC_PATHS], repo_dir, timeout
            ).split("\0") if path
        ]
        if staged:
            # Pass the staged files explicitly so nothing else in the index is committed.
            _git_checked(["commit", "-q", "-m", message, "--", *staged], repo_dir, timeout)
            logger.info(f"Committed {len(staged)} monitor output file(s): {message}")
        else:
            logger.info("No monitor output changes to commit")

        if not config.get("git_push", True):
            return True

        _push_ahead_commits(config, repo_dir, timeout)
        return True
    except (RuntimeError, OSError, ValueError, subprocess.TimeoutExpired) as e:
        logger.error(f"Git sync failed: {e}")
        send_alert_notification(
            "⚠️ CoinGlass Doc Monitor git 同步失败",
            str(e)[:3500],
            [{"name": "repo", "value": str(repo_dir), "inline": False}],
            config,
        )
        return False


def run_check(force_init: bool = False, dry_run: bool = False, test_notify: bool = False):
    """执行检查"""
    logger.info("Starting document check...")
    config = load_config()

    # 如果是测试通知
    if test_notify:
        logger.info("Sending test notification...")
        test_changes = {
            "added": ["/reference/test-new-endpoint"],
            "removed": [],
            "content_changed": ["/reference/authentication"]
        }
        notified_test_changes = filter_changes_for_notification(test_changes, config)
        if any(notified_test_changes.values()):
            send_discord_notification(notified_test_changes, config)
        else:
            logger.info("Test notification skipped because notify_on filtered all test events")
        return

    # 获取当前导航结构（优先 llms.txt，失败时回退到 HTML/browser）
    logger.info("Fetching current navigation structure...")
    current_urls = fetch_nav_urls(save_llms_snapshot=not dry_run, config=config)

    if not current_urls:
        abort_check(
            "Failed to fetch navigation URLs from llms.txt, HTML, and browser fallbacks.",
            config,
            dry_run,
            fields=[{"name": "base_url", "value": config["base_url"], "inline": False}]
        )
        return

    logger.info(f"Found {len(current_urls)} URLs")

    # 加载历史数据，先做结构级保护，避免异常索引导致后续误更新。
    old_nav = load_json(NAV_STRUCTURE_FILE)
    old_hashes = load_json(CONTENT_HASHES_FILE)
    old_urls = old_nav.get('urls', []) if old_nav else []
    comparison_nav = None if force_init else old_nav

    count_reason = low_endpoint_count_reason(len(current_urls), comparison_nav, config)
    if count_reason:
        abort_check(
            count_reason,
            config,
            dry_run,
            fields=[
                {"name": "previous_count", "value": str(len(old_urls)), "inline": True},
                {"name": "current_count", "value": str(len(current_urls)), "inline": True}
            ]
        )
        return

    structure_reason = None if force_init else structure_change_reason(old_urls, current_urls, config)
    if structure_reason:
        structure_changes = compare_nav_structure(old_urls, current_urls)
        abort_check(
            structure_reason,
            config,
            dry_run,
            fields=[
                {"name": "previous_count", "value": str(len(old_urls)), "inline": True},
                {"name": "current_count", "value": str(len(current_urls)), "inline": True},
                {"name": "added_sample", "value": "\n".join(structure_changes["added"][:10]) or "none", "inline": False},
                {"name": "removed_sample", "value": "\n".join(structure_changes["removed"][:10]) or "none", "inline": False}
            ]
        )
        return

    # 并发获取内容哈希
    logger.info(f"Fetching content hashes with {config.get('max_workers', 8)} workers...")
    current_hashes, content_cache, failed_urls = fetch_all_content_hashes(current_urls, config)

    logger.info(f"Got {len(current_hashes)} valid endpoints")

    failure_reason = content_failure_reason(failed_urls, len(current_urls), config)
    if failure_reason:
        abort_check(
            failure_reason,
            config,
            dry_run,
            fields=[
                {"name": "failed_sample", "value": "\n".join(failed_urls[:10]) or "none", "inline": False},
                {"name": "valid_count", "value": str(len(current_hashes)), "inline": True},
                {"name": "expected_count", "value": str(len(current_urls)), "inline": True}
            ]
        )
        return

    valid_count_reason = low_endpoint_count_reason(len(current_hashes), comparison_nav, config)
    if valid_count_reason:
        abort_check(
            valid_count_reason,
            config,
            dry_run,
            fields=[
                {"name": "previous_count", "value": str(len(old_urls)), "inline": True},
                {"name": "valid_count", "value": str(len(current_hashes)), "inline": True},
                {"name": "nav_count", "value": str(len(current_urls)), "inline": True}
            ]
        )
        return

    # 如果是首次运行或强制初始化
    if force_init or old_nav is None or old_hashes is None:
        logger.info("Initializing baseline data...")

        if dry_run:
            logger.info(f"Dry run: would initialize baseline with {len(current_hashes)} endpoints")
            return

        # 保存导航结构
        nav_data = {
            "last_updated": datetime.now(timezone.utc).isoformat(),
            "urls": list(current_hashes.keys())
        }
        save_json(NAV_STRUCTURE_FILE, nav_data)

        # 保存内容哈希
        hashes_data = {
            "last_updated": datetime.now(timezone.utc).isoformat(),
            "hashes": current_hashes
        }
        save_json(CONTENT_HASHES_FILE, hashes_data)

        # 生成完整文档
        full_docs = generate_full_docs(nav_data, content_cache)
        write_text_atomic(FULL_DOCS_FILE, full_docs)

        logger.info("Baseline initialized successfully")
        sync_to_git(config, f"data: initialize baseline ({len(current_hashes)} endpoints)")

        # 发送初始化完成通知
        if not dry_run:
            init_embed = {
                "title": "✅ CoinGlass Doc Monitor 初始化完成",
                "color": 3066993,  # 绿色
                "fields": [
                    {"name": "📊 端点数量", "value": str(len(current_hashes)), "inline": True},
                    {"name": "📁 文档路径", "value": str(FULL_DOCS_FILE), "inline": False}
                ],
                "footer": {"text": "CoinGlass Doc Monitor"},
                "timestamp": datetime.now(timezone.utc).isoformat()
            }
            try:
                post_discord_payload(config['discord_webhook'], {"embeds": [init_embed]}, config=config)
            except (HTTPError, *NETWORK_ERRORS) as e:
                logger.error(f"Failed to send initialization notification: {e}")

        return

    # 比较变化
    old_urls = old_nav.get('urls', [])
    structure_changes = compare_nav_structure(old_urls, list(current_hashes.keys()))
    previous_full_docs = (
        FULL_DOCS_FILE.read_text(encoding='utf-8') if FULL_DOCS_FILE.exists() else None
    )
    content_changes = compare_content_hashes(
        old_hashes.get('hashes', {}),
        current_hashes,
        content_cache=content_cache,
        previous_full_docs=previous_full_docs,
    )

    changes = {
        "added": structure_changes['added'],
        "removed": structure_changes['removed'],
        "content_changed": content_changes
    }

    has_changes = any([changes['added'], changes['removed'], changes['content_changed']])

    if has_changes:
        logger.info(f"Changes detected: +{len(changes['added'])} -{len(changes['removed'])} ~{len(changes['content_changed'])}")

        if not dry_run:
            generated_at = datetime.now(timezone.utc)
            dated_docs_file = dated_full_docs_file(generated_at)
            nav_data = {
                "last_updated": generated_at.isoformat(),
                "urls": list(current_hashes.keys())
            }
            hashes_data = {
                "last_updated": generated_at.isoformat(),
                "hashes": current_hashes
            }

            full_docs = generate_full_docs(nav_data, content_cache, generated_at=generated_at)
            notified_changes = filter_changes_for_notification(changes, config)
            if any(notified_changes.values()):
                # 在临时目录暂存完整文档附件，仅在通知成功后原子写入 docs/ 和 data/，避免失败留下脏归档。
                with tempfile.TemporaryDirectory(prefix="cg_doc_stage_") as staging_dir:
                    staged_attachment = Path(staging_dir) / dated_docs_file.name
                    write_text_atomic(staged_attachment, full_docs)
                    notification_sent = send_discord_notification(
                        notified_changes, config, attachment_path=staged_attachment
                    )

                if not notification_sent:
                    logger.error("Change notification failed; baseline data and docs were not updated")
                    return
            else:
                logger.info("Changes detected, but none match notify_on config; skipping Discord notification")

            # 更新完整文档归档与基准数据
            _commit_baseline_and_docs(full_docs, dated_docs_file, nav_data, hashes_data)

            logger.info("Baseline updated")
    else:
        logger.info("No changes detected")
        if not dry_run:
            send_heartbeat_notification(len(current_hashes), config)

    # 保存检查记录（无变化时只更新本地 last_check.json，不制造无意义的空改动 git commit）
    last_check = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "total_endpoints": len(current_hashes),
        "changes_detected": has_changes,
        "added_count": len(changes['added']),
        "removed_count": len(changes['removed']),
        "content_changed_count": len(changes['content_changed'])
    }
    if not dry_run:
        save_json(LAST_CHECK_FILE, last_check)
        if has_changes:
            summary = f"+{len(changes['added'])} -{len(changes['removed'])} ~{len(changes['content_changed'])}"
            sync_to_git(
                config,
                f"data: doc check {last_check['timestamp'][:19]}Z ({summary}, {len(current_hashes)} endpoints)",
            )
        else:
            push_unpushed_commits(config)
    else:
        logger.info("Dry run: not updating last_check.json")

    logger.info("Check completed")


def run_watch(dry_run: bool = False):
    """按配置间隔常驻运行检查任务"""
    logger.info("Starting watch mode...")

    while True:
        try:
            run_check(dry_run=dry_run)
        except Exception as e:
            logger.exception(f"Unexpected error during scheduled check: {e}")
            if not dry_run:
                try:
                    alert_config = load_config()
                    if alert_config.get("discord_webhook"):
                        send_alert_notification(
                            "🚨 CoinGlass Doc Monitor 异常",
                            f"Unexpected error during check: {type(e).__name__}: {e}",
                            [
                                {
                                    "name": "保护动作",
                                    "value": "已记录异常并休眠至下一轮计划检查，避免立即重抓全部页面。",
                                    "inline": False,
                                }
                            ],
                            alert_config,
                        )
                except Exception as alert_err:
                    logger.error(f"Failed to send watch-loop error alert: {alert_err}")

        try:
            config = load_config()
        except Exception as e:
            logger.error(f"Failed to load config for watch interval, defaulting to 24h: {e}")
            config = {}

        interval_hours = float(config.get("check_interval_hours", 24))
        sleep_seconds = max(60, int(interval_hours * 3600))
        logger.info(f"Next check in {interval_hours:g} hours")

        try:
            time.sleep(sleep_seconds)
        except KeyboardInterrupt:
            logger.info("Watch mode stopped")
            return


def main():
    import argparse

    parser = argparse.ArgumentParser(description='CoinGlass API Documentation Monitor')
    parser.add_argument('--init', action='store_true', help='Force initialize baseline data')
    parser.add_argument('--check', action='store_true', help='Run check (default action)')
    parser.add_argument('--watch', action='store_true', help='Run continuously using check_interval_hours')
    parser.add_argument('--dry-run', action='store_true', help='Dry run without updating data')
    parser.add_argument('--test-notify', action='store_true', help='Send test notification')

    args = parser.parse_args()

    if args.test_notify:
        run_check(test_notify=True)
    elif args.watch:
        run_watch(dry_run=args.dry_run)
    elif args.init:
        run_check(force_init=True, dry_run=args.dry_run)
    else:
        run_check(dry_run=args.dry_run)


if __name__ == '__main__':
    main()

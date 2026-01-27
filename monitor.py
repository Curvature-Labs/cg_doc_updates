#!/usr/bin/env python3
"""
CoinGlass API 文档监控系统
每日检查文档变化，发送 Discord 通知
"""

import json
import hashlib
import logging
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional
from urllib.request import urlopen, Request
from urllib.error import URLError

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

# 设置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOGS_DIR / "monitor.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def load_config() -> dict:
    """加载配置文件"""
    with open(CONFIG_FILE, 'r') as f:
        return json.load(f)


def load_json(filepath: Path) -> Optional[dict]:
    """加载 JSON 文件"""
    if filepath.exists():
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    return None


def save_json(filepath: Path, data: dict):
    """保存 JSON 文件"""
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def fetch_url(url: str, timeout: int = 30) -> Optional[str]:
    """获取 URL 内容"""
    try:
        req = Request(url, headers={'User-Agent': 'CoinGlass-Doc-Monitor/1.0'})
        with urlopen(req, timeout=timeout) as response:
            return response.read().decode('utf-8')
    except URLError as e:
        logger.error(f"Failed to fetch {url}: {e}")
        return None


def fetch_nav_urls_html() -> list[str]:
    """从静态 HTML 获取导航 URL（快速但可能不完整）"""
    config = load_config()
    base_url = config['base_url']
    html = fetch_url(f"{base_url}/reference/getting-started-with-your-api")

    if not html:
        return []

    pattern = r'href="(/reference/[^"]+)"'
    matches = re.findall(pattern, html)
    urls = list(dict.fromkeys(matches))
    urls = [u for u in urls if u != '/reference']
    return urls


def fetch_nav_urls_browser() -> list[str]:
    """使用 agent-browser 获取导航 URL（完整但较慢）"""
    config = load_config()
    base_url = config['base_url']
    start_url = f"{base_url}/reference/getting-started-with-your-api"

    logger.info("Using agent-browser to fetch navigation URLs...")

    try:
        # 打开页面
        result = subprocess.run(
            ['agent-browser', 'open', start_url],
            capture_output=True, text=True, timeout=60
        )
        if result.returncode != 0:
            logger.error(f"agent-browser open failed: {result.stderr}")
            return []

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

        # 关闭浏览器
        subprocess.run(['agent-browser', 'close'], capture_output=True, timeout=10)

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
        subprocess.run(['agent-browser', 'close'], capture_output=True, timeout=10)
        return []
    except Exception as e:
        logger.error(f"agent-browser error: {e}")
        subprocess.run(['agent-browser', 'close'], capture_output=True, timeout=10)
        return []


def fetch_nav_urls(max_retries: int = 3) -> list[str]:
    """
    获取所有导航 URL

    策略：
    1. 使用 HTML 方式，带重试机制
    2. 如果 HTML 方式完全失败，自动回退到 agent-browser
    """
    # 方法1: 静态 HTML（带重试）
    for attempt in range(max_retries):
        logger.info(f"Fetching navigation URLs from HTML (attempt {attempt + 1}/{max_retries})...")
        html_urls = fetch_nav_urls_html()

        if html_urls:
            logger.info(f"HTML method found {len(html_urls)} URLs")
            return html_urls

        if attempt < max_retries - 1:
            logger.warning(f"HTML method failed, retrying in 5 seconds...")
            time.sleep(5)

    # 方法2: agent-browser 回退（当 HTML 完全失败时）
    logger.warning("HTML method failed after all retries, falling back to agent-browser...")
    browser_urls = fetch_nav_urls_browser()

    if browser_urls:
        logger.info(f"agent-browser found {len(browser_urls)} URLs")
        return browser_urls

    logger.error("Both HTML and browser methods failed")
    return []


def fetch_content_md5(href: str) -> Optional[tuple[str, str]]:
    """获取端点内容的 MD5 哈希和内容"""
    config = load_config()
    url = f"{config['base_url']}{href}.md"
    content = fetch_url(url)

    if not content:
        return None

    # 检查是否为重定向页面
    if content.startswith("Found. Redirecting") or content.startswith("Moved Permanently"):
        return None

    # 检查是否为 HTML 页面（分类页面会返回完整 HTML）
    if content.startswith("<!DOCTYPE") or content.startswith("<html"):
        return None

    md5 = hashlib.md5(content.encode('utf-8')).hexdigest()
    return md5, content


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


def compare_content_hashes(old_hashes: dict, new_hashes: dict) -> list[str]:
    """比较内容哈希，返回变动的端点"""
    changed = []

    for href, new_data in new_hashes.items():
        if href in old_hashes:
            if old_hashes[href].get('md5') != new_data.get('md5'):
                changed.append(href)

    return sorted(changed)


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

    payload = json.dumps({"embeds": [embed]}).encode('utf-8')

    try:
        req = Request(
            webhook_url,
            data=payload,
            headers={
                'Content-Type': 'application/json',
                'User-Agent': 'CoinGlass-Doc-Monitor/1.0'
            },
            method='POST'
        )
        with urlopen(req, timeout=30) as response:
            if response.status in [200, 204]:
                logger.info("Heartbeat notification sent")
            else:
                logger.error(f"Heartbeat notification failed: {response.status}")
    except URLError as e:
        logger.error(f"Failed to send heartbeat notification: {e}")


def send_discord_notification(changes: dict, config: dict):
    """发送 Discord Embedded Message 通知"""
    webhook_url = config['discord_webhook']

    added = changes.get('added', [])
    removed = changes.get('removed', [])
    content_changed = changes.get('content_changed', [])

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

    embed = {
        "title": "🔔 CoinGlass API 文档更新",
        "color": 5814783,  # 蓝色
        "fields": fields,
        "footer": {"text": "CoinGlass Doc Monitor"},
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    payload = json.dumps({"embeds": [embed]}).encode('utf-8')

    try:
        req = Request(
            webhook_url,
            data=payload,
            headers={
                'Content-Type': 'application/json',
                'User-Agent': 'CoinGlass-Doc-Monitor/1.0'
            },
            method='POST'
        )
        with urlopen(req, timeout=30) as response:
            if response.status in [200, 204]:
                logger.info("Discord notification sent successfully")
            else:
                logger.error(f"Discord notification failed: {response.status}")
    except URLError as e:
        logger.error(f"Failed to send Discord notification: {e}")


def extract_title(content: str) -> str:
    """从 Markdown 内容中提取第一个 # 标题"""
    for line in content.split('\n'):
        if line.startswith('# '):
            return line[2:].strip()
    return "Untitled"


def adjust_heading_level(content: str, base_level: int = 4) -> str:
    """
    调整 Markdown 标题级别
    - 第一个 # 标题转换为 base_level (####)
    - 后续的 # 标题都比 base_level 低一级 (#####)
    - 其他标题相应调整
    """
    if not content:
        return content

    lines = content.split('\n')
    result = []
    found_first_h1 = False

    for line in lines:
        match = re.match(r'^(#{1,6})\s+(.+)', line)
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
            result.append(f"{new_hashes} {title_text}")
        else:
            result.append(line)

    return '\n'.join(result)


def generate_full_docs(nav_structure: dict, content_cache: dict) -> str:
    """生成完整文档（带目录和标题层级调整）"""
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
        f"> Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}",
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
        adjusted_content = adjust_heading_level(ep['content'], base_level=4)
        lines.append(adjusted_content)
        lines.append("\n\n---\n\n")

    return '\n'.join(lines)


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
        send_discord_notification(test_changes, config)
        return

    # 获取当前导航结构（自动重试，失败时回退到 browser）
    logger.info("Fetching current navigation structure...")
    current_urls = fetch_nav_urls()

    if not current_urls:
        logger.error("Failed to fetch navigation URLs")
        return

    logger.info(f"Found {len(current_urls)} URLs")

    # 过滤重定向页面，获取内容哈希
    logger.info("Fetching content hashes...")
    current_hashes = {}
    content_cache = {}

    for i, href in enumerate(current_urls):
        result = fetch_content_md5(href)
        if result:
            md5, content = result
            current_hashes[href] = {
                "md5": md5,
                "last_checked": datetime.now(timezone.utc).isoformat()
            }
            content_cache[href] = {
                "md5": md5,
                "content": content
            }

        if (i + 1) % 20 == 0:
            logger.info(f"Progress: {i + 1}/{len(current_urls)}")

        time.sleep(0.1)  # 避免请求过快

    logger.info(f"Got {len(current_hashes)} valid endpoints")

    # 加载历史数据
    old_nav = load_json(NAV_STRUCTURE_FILE)
    old_hashes = load_json(CONTENT_HASHES_FILE)

    # 如果是首次运行或强制初始化
    if force_init or old_nav is None or old_hashes is None:
        logger.info("Initializing baseline data...")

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
        with open(FULL_DOCS_FILE, 'w', encoding='utf-8') as f:
            f.write(full_docs)

        logger.info("Baseline initialized successfully")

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
            payload = json.dumps({"embeds": [init_embed]}).encode('utf-8')
            try:
                req = Request(
                    config['discord_webhook'],
                    data=payload,
                    headers={
                        'Content-Type': 'application/json',
                        'User-Agent': 'CoinGlass-Doc-Monitor/1.0'
                    },
                    method='POST'
                )
                with urlopen(req, timeout=30):
                    pass
            except:
                pass

        return

    # 比较变化
    old_urls = old_nav.get('urls', [])
    structure_changes = compare_nav_structure(old_urls, list(current_hashes.keys()))
    content_changes = compare_content_hashes(old_hashes.get('hashes', {}), current_hashes)

    changes = {
        "added": structure_changes['added'],
        "removed": structure_changes['removed'],
        "content_changed": content_changes
    }

    has_changes = any([changes['added'], changes['removed'], changes['content_changed']])

    if has_changes:
        logger.info(f"Changes detected: +{len(changes['added'])} -{len(changes['removed'])} ~{len(changes['content_changed'])}")

        if not dry_run:
            # 发送通知
            send_discord_notification(changes, config)

            # 更新基准数据
            nav_data = {
                "last_updated": datetime.now(timezone.utc).isoformat(),
                "urls": list(current_hashes.keys())
            }
            save_json(NAV_STRUCTURE_FILE, nav_data)

            hashes_data = {
                "last_updated": datetime.now(timezone.utc).isoformat(),
                "hashes": current_hashes
            }
            save_json(CONTENT_HASHES_FILE, hashes_data)

            # 更新完整文档
            full_docs = generate_full_docs(nav_data, content_cache)
            with open(FULL_DOCS_FILE, 'w', encoding='utf-8') as f:
                f.write(full_docs)

            logger.info("Baseline updated")
    else:
        logger.info("No changes detected")
        if not dry_run:
            send_heartbeat_notification(len(current_hashes), config)

    # 保存检查记录
    last_check = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "total_endpoints": len(current_hashes),
        "changes_detected": has_changes,
        "added_count": len(changes['added']),
        "removed_count": len(changes['removed']),
        "content_changed_count": len(changes['content_changed'])
    }
    save_json(LAST_CHECK_FILE, last_check)

    logger.info("Check completed")


def main():
    import argparse

    parser = argparse.ArgumentParser(description='CoinGlass API Documentation Monitor')
    parser.add_argument('--init', action='store_true', help='Force initialize baseline data')
    parser.add_argument('--check', action='store_true', help='Run check (default action)')
    parser.add_argument('--dry-run', action='store_true', help='Dry run without updating data')
    parser.add_argument('--test-notify', action='store_true', help='Send test notification')

    args = parser.parse_args()

    if args.test_notify:
        run_check(test_notify=True)
    elif args.init:
        run_check(force_init=True, dry_run=args.dry_run)
    else:
        run_check(dry_run=args.dry_run)


if __name__ == '__main__':
    main()

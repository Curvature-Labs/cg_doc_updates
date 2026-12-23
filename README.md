# CoinGlass API Documentation Monitor

自动监控 [CoinGlass API V4](https://docs.coinglass.com) 文档变化，检测新增/删除端点或内容变动，发送 Discord 通知。

## 项目用途

这个项目会抓取 CoinGlass API V4 文档站点的 `/reference/*` 页面：

1. 解析导航结构，找出当前可用端点。
2. 读取每个端点的 Markdown 内容（`URL + .md`）。
3. 与 `data/` 里的基准 JSON 对比，判断是否有新增、删除或内容变化。
4. 变化时更新 `data/` 和 `docs/coinglass_api_v4_docs.md`，并通过 Discord webhook 通知。
5. 没有变化时发送 heartbeat 通知。

## 功能

- 每日自动检查文档变化
- 检测新增/删除的 API 端点
- 检测端点内容变动（基于 MD5 哈希）
- Discord Embedded Message 通知
- 维护完整文档副本

## 目录结构

```
.
├── monitor.py              # 主监控脚本
├── config.json.example     # 配置样例
├── config.json             # 本地配置文件（需手动创建，已被 .gitignore 忽略）
├── systemd_setup.sh         # systemd 用户服务安装/管理脚本
├── data/
│   ├── nav_structure.json  # 导航结构基准
│   ├── content_hashes.json # 内容哈希基准
│   ├── last_check.json     # 上次检查记录
│   └── llms.txt            # 最近一次抓取的 llms.txt 快照
├── docs/
│   └── coinglass_api_v4_docs.md  # 完整文档
└── logs/
    └── monitor.log         # 运行日志
```

## 配置

需要从样例复制一份本地配置：

```bash
cp config.json.example config.json
```

然后编辑 `config.json`：

```json
{
  "discord_webhook": "https://discord.com/api/webhooks/...",
  "base_url": "https://docs.coinglass.com",
  "check_interval_hours": 24,
  "notify_on": ["new_endpoint", "removed_endpoint", "content_change"],
  "llms_path": "/llms.txt",
  "min_endpoint_count": 100,
  "min_endpoint_ratio": 0.6,
  "max_endpoint_growth_ratio": 1.6,
  "max_structure_change_ratio": 0.5,
  "max_content_failure_count": 0,
  "max_content_failure_ratio": 0.0,
  "max_workers": 8,
  "attach_full_docs_on_change": true,
  "max_attachment_bytes": 10485760,
  "request_timeout_seconds": 30,
  "request_retries": 3,
  "request_retry_delay_seconds": 2,
  "request_backoff_factor": 2
}
```

当前脚本实际会读取：

- `discord_webhook`：Discord webhook 地址。普通 `--check` 会在有变化时发变更通知，没有变化时发 heartbeat。
- `base_url`：文档站点地址，默认 `https://docs.coinglass.com`。
- `check_interval_hours`：`--watch` 常驻模式下两次检查之间的间隔，单位小时。
- `llms_path`：ReadMe 生成的文档索引路径，默认 `/llms.txt`。
- `min_endpoint_count`：本次有效端点数低于该值时中止更新，防止误清空基准。
- `min_endpoint_ratio`：本次有效端点数低于旧基准指定比例时中止更新。
- `max_endpoint_growth_ratio`：本次端点数相对旧基准异常增长时中止更新。
- `max_structure_change_ratio`：新增和删除总量相对旧基准过高时中止更新。
- `max_content_failure_count` / `max_content_failure_ratio`：Markdown 内容抓取失败超过阈值时中止更新。
- `max_workers`：并发抓取 Markdown 内容的线程数。
- `attach_full_docs_on_change`：有变更时是否把最新版完整文档作为 Discord 附件发送。
- `max_attachment_bytes`：附件大小上限，默认 10 MiB，对齐 Discord webhook 默认上传限制。
- `request_timeout_seconds` / `request_retries` / `request_retry_delay_seconds` / `request_backoff_factor`：网络请求超时、重试次数和退避策略。
- `notify_on`：控制触发 Discord 变更通知的事件类型，支持 `new_endpoint`、`removed_endpoint`、`content_change`。
- `git_autocommit`：检测到文档变化并成功更新基准后，把 `data/` 和 `docs/` 下的输出提交到 Git（默认 `false`，服务器上设为 `true`）。无变化检查仅更新本地 `data/last_check.json` 并发送 heartbeat，不会制造空变动的日常 Git 提交。只暂存 `data/` 和 `docs/`，代码和配置改动不会被监控程序提交。
- `git_push`：提交后推送到当前分支的远端（默认 `true`，也支持可选 `git_remote` / `git_branch` 指定目标远端与分支）。推送被拒绝且远端有新提交时先合并再推送；若因瞬时故障推送失败会发 Discord 告警，后续检查（即使文档无新增变化）也会在不创建空状态提交的前提下自动补推积压提交。
- `git_timeout_seconds`：单个 git 命令的超时，默认 120 秒。

`config.json` 包含 webhook secret，不要提交到仓库。

## 依赖

- Python 3.9+。
- 不需要安装第三方 Python 包，脚本只使用标准库。
- `agent-browser` 是可选依赖，只在静态 HTML 抓取失败时作为备用方案使用。

## 使用方法

可选：如果希望 systemd 固定使用项目内 Python，可以先创建虚拟环境。项目没有额外包需要安装。

```bash
python3 -m venv .venv
```

脚本会自动创建 `logs/`、`data/` 和 `docs/` 目录；`systemd_setup.sh` 也会在安装服务前创建 `logs/`。

### 查看帮助

```bash
python3 monitor.py --help
```

### 手动检查

```bash
python3 monitor.py --check
```

直接运行 `python3 monitor.py` 也等同于执行检查。

### Systemd 常驻运行

交互式菜单：

```bash
chmod +x systemd_setup.sh
./systemd_setup.sh
```

菜单会显示当前服务状态，并提供安装、启动、停止、重启、查看日志、开机启动和卸载等选项。

也可以直接用命令安装：

```bash
chmod +x systemd_setup.sh
./systemd_setup.sh install
```

安装脚本会创建、启用并启动用户级 systemd service：`coinglass-doc-monitor.service`。服务启动后会立即检查一次，之后按 `config.json` 里的 `check_interval_hours` 继续运行。当前配置是每 24 小时检查一次；如果没有变化，每次成功检查都会发送 heartbeat。

安装脚本还会尝试执行 `loginctl enable-linger "$USER"`，让用户级服务可以在开机后自动启动，不依赖交互式登录。如果当前系统权限不允许自动设置，脚本会打印需要手动执行的命令。

查看状态和日志：

```bash
./systemd_setup.sh status
./systemd_setup.sh logs
./systemd_setup.sh file-logs
tail -f logs/monitor.log
```

重启或停止：

```bash
./systemd_setup.sh restart
./systemd_setup.sh stop
```

卸载服务：

```bash
./systemd_setup.sh uninstall
```

### Git 自动提交

开启 `git_autocommit` 后，仅在检测到实际文档变更（或初始化基准）时产生提交，提交信息形如 `data: doc check 2026-11-08T21:46:40Z (+1 -0 ~2, 188 endpoints)`；无变化的日常检查只更新本地 `data/last_check.json` 并发送 heartbeat，不向仓库提交 `"no changes"` 记录。提交作者取仓库的 Git 配置，推送使用运行用户的 Git 凭据（服务器上是 `gh auth git-credential`）。`--dry-run` 和中止的检查不会提交。

Git 同步的测试使用临时仓库运行：`python3 -m unittest tests.test_git_sync`。

CI（`.github/workflows/ci.yml`）在组织的 `curv-ci` runner pool 上对每个 PR 跑 `scripts/ci.sh` 的全部步骤（`setup`、`check`、`test`）。克隆后执行一次 `git config core.hooksPath .githooks`，推送前会自动跑其中约 1 秒的 `check`。

### 测试 Discord 通知

```bash
python3 monitor.py --test-notify
```

### 模拟运行（不更新数据）

```bash
python3 monitor.py --dry-run
```

`--dry-run` 仍会抓取线上文档并与本地基准比较，但不会更新 `data/`、不会更新完整文档，也不会发送 Discord 通知。

### 重新初始化基准数据

```bash
python3 monitor.py --init
```

这会用当前线上文档重建 `data/nav_structure.json`、`data/content_hashes.json` 和 `docs/coinglass_api_v4_docs.md`。

## Discord 通知格式

检测到变化时发送 Embedded Message：

- **变动摘要**：+N 新增 | -N 删除 | ~N 更新
- **新增端点**：列出新增的 API 路径
- **删除端点**：列出删除的 API 路径
- **内容变动**：列出内容有变化的端点
- **完整文档附件**：默认附带日期开头的完整文档归档，如 `2026-05-30_213000_UTC_coinglass_api_v4_docs.md`

## 检测原理

1. **导航结构检测**：优先读取 `https://docs.coinglass.com/llms.txt`，提取所有 `/reference/*.md` 链接，并保存快照到 `data/llms.txt`。
2. **内容变动检测**：并发读取每个端点的 Markdown 内容，计算 MD5 哈希与基准对比。
3. **安全保护**：如果本次端点数异常减少、异常增加、新增/删除比例过大，或内容抓取失败超过阈值，脚本会中止，不更新 `data/`，并发送 Discord 异常告警。

## 容错机制

### URL 抓取策略
1. **主要方式**：读取 `llms.txt`（最快且完整）
2. **备用方式**：解析 `/reference` HTML
3. **自动回退**：全部失败后，尝试使用 `agent-browser` 完整抓取
4. **请求重试**：网络错误、超时、429 和 5xx 会按配置自动重试并指数退避

### 内容过滤
- 自动过滤重定向页面（返回 "Found. Redirecting"）
- 自动过滤 HTML 页面（分类页面返回完整 HTML 而非 Markdown）

## 日志

- `logs/monitor.log`：脚本运行日志（使用 `RotatingFileHandler` 自动按 10 MiB × 5 份轮转）
- `journalctl --user -u coinglass-doc-monitor.service -f`：systemd 服务日志

## License

MIT

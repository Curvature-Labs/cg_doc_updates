# Claude Code 项目指南

## 项目概述

CoinGlass API 文档监控系统，自动检测 https://docs.coinglass.com 的 API 文档变化。

## 核心文件

| 文件 | 用途 |
|------|------|
| `monitor.py` | 主监控脚本 |
| `config.json` | Discord webhook 和基础配置 |
| `data/nav_structure.json` | 导航结构基准（URL 列表） |
| `data/content_hashes.json` | 内容 MD5 哈希基准 |
| `docs/coinglass_api_v4_docs.md` | 完整文档副本 |

## 关键函数

### monitor.py

- `fetch_nav_urls_html()`: 从静态 HTML 提取导航链接（快速）
- `fetch_nav_urls_browser()`: 使用 agent-browser 提取导航链接（完整，备用）
- `fetch_nav_urls()`: 主入口，带重试机制，失败时自动回退到 browser
- `fetch_content_md5(href)`: 获取端点内容的 MD5 哈希，通过 URL + `.md` 后缀
- `compare_nav_structure()`: 对比新旧导航，检测新增/删除端点
- `compare_content_hashes()`: 对比内容哈希，检测变动
- `send_discord_notification()`: 发送 Discord Embedded Message
- `generate_full_docs()`: 拼接所有端点内容生成完整文档（带目录和标题调整）
- `adjust_heading_level()`: 调整 Markdown 标题层级
- `run_check()`: 主流程编排

## 运行命令

```bash
# 常规检查
python3 monitor.py --check

# 测试通知
python3 monitor.py --test-notify

# 干跑（不更新数据）
python3 monitor.py --dry-run

# 重新初始化
python3 monitor.py --init
```

## 技术细节

### CoinGlass 文档获取

- 导航页：`https://docs.coinglass.com/reference/getting-started-with-your-api`
- 端点内容：URL + `.md` 后缀，如 `/reference/coins.md`
- 重定向页面返回 `Found. Redirecting` 或 `Moved Permanently`，需跳过

### Discord Webhook

- 需要自定义 User-Agent，否则返回 403
- 使用 Embedded Message 格式

### 定时任务

```bash
# cron 示例（每天 UTC 8:00）
0 8 * * * /usr/bin/python3 /path/to/monitor.py --check >> /path/to/logs/cron.log 2>&1
```

## 修改注意事项

1. **Discord 请求必须带 User-Agent**：否则 403 Forbidden
2. **重定向页面需过滤**：检查内容是否以 `Found. Redirecting` 开头
3. **HTML 页面需过滤**：分类页面返回完整 HTML 而非 Markdown
4. **请求频率控制**：`time.sleep(0.1)` 避免过快

## 容错机制

### URL 抓取
1. HTML 方式失败时自动重试 3 次
2. 全部失败后自动回退到 agent-browser
3. agent-browser 会点击展开所有折叠的导航菜单

### 依赖
- agent-browser 作为备用抓取方式，需要安装

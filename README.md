# CoinGlass API Documentation Monitor

自动监控 [CoinGlass API V4](https://docs.coinglass.com) 文档变化，检测新增/删除端点或内容变动，发送 Discord 通知。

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
├── config.json             # 配置文件
├── cron_setup.sh           # cron 安装脚本
├── data/
│   ├── nav_structure.json  # 导航结构基准
│   ├── content_hashes.json # 内容哈希基准
│   └── last_check.json     # 上次检查记录
├── docs/
│   └── coinglass_api_v4_docs.md  # 完整文档
└── logs/
    ├── monitor.log         # 运行日志
    └── cron.log            # cron 执行日志
```

## 配置

编辑 `config.json`：

```json
{
  "discord_webhook": "https://discord.com/api/webhooks/...",
  "base_url": "https://docs.coinglass.com",
  "check_interval_hours": 24,
  "notify_on": ["new_endpoint", "removed_endpoint", "content_change"]
}
```

## 使用方法

### 手动检查

```bash
python3 monitor.py --check
```

### 测试 Discord 通知

```bash
python3 monitor.py --test-notify
```

### 模拟运行（不更新数据）

```bash
python3 monitor.py --dry-run
```

### 重新初始化基准数据

```bash
python3 monitor.py --init
```

## 定时任务

设置每天 UTC 8:00 执行：

```bash
# 查看当前 cron
crontab -l

# 添加定时任务（修改路径为实际安装位置）
0 8 * * * /usr/bin/python3 /path/to/monitor.py --check >> /path/to/logs/cron.log 2>&1
```

## Discord 通知格式

检测到变化时发送 Embedded Message：

- **变动摘要**：+N 新增 | -N 删除 | ~N 更新
- **新增端点**：列出新增的 API 路径
- **删除端点**：列出删除的 API 路径
- **内容变动**：列出内容有变化的端点

## 检测原理

1. **导航结构检测**：解析网站 HTML，提取所有 `/reference/*` 链接，与基准对比
2. **内容变动检测**：对每个端点 URL 添加 `.md` 后缀获取 Markdown 内容，计算 MD5 哈希与基准对比

## 容错机制

### URL 抓取策略
1. **主要方式**：静态 HTML 解析（快速）
2. **重试机制**：HTML 失败时自动重试 3 次，每次间隔 5 秒
3. **自动回退**：全部重试失败后，自动使用 `agent-browser` 完整抓取

### 内容过滤
- 自动过滤重定向页面（返回 "Found. Redirecting"）
- 自动过滤 HTML 页面（分类页面返回完整 HTML 而非 Markdown）

## 依赖

- Python 3.x（标准库，无需额外安装）
- agent-browser（可选，作为备用抓取方式）

## 日志

- `logs/monitor.log`：脚本运行日志
- `logs/cron.log`：cron 执行日志

## License

MIT

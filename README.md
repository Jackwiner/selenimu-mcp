# Edge Selenium MCP Server

使用 Microsoft Edge 调试模式控制浏览器，保留扩展，支持 MCP 协议。

## 功能特点

- ✅ 自动启动 Edge（调试模式，保留扩展）
- ✅ 页面操作（导航、截图、执行脚本）
- ✅ 标签页管理（列出、切换、新建、关闭）
- ✅ 元素操作（点击、输入、获取文本）
- ✅ 模块化设计，易于扩展

## 快速开始

### 1. 安装依赖

```bash
pip install selenium mcp
```

### 2. 启动 MCP 服务器

```bash
python mcp_server.py
```

或在 Claude Code 中配置使用（见下文）。

## MCP 工具列表

### 浏览器控制

| 工具 | 描述 | 参数 |
|------|------|------|
| `edge_start` | 启动 Edge 浏览器 | `auto_start` (可选) |
| `edge_stop` | 关闭 Edge 浏览器 | - |

### 页面操作

| 工具 | 描述 | 参数 |
|------|------|------|
| `edge_navigate` | 导航到 URL | `url`, `tab_index` (可选) |
| `edge_page_info` | 获取页面信息 | - |
| `edge_get_source` | 获取页面源码 | - |
| `edge_screenshot` | 截图 | `path` (可选) |
| `edge_execute_script` | 执行 JavaScript | `script` |

### 标签页操作

| 工具 | 描述 | 参数 |
|------|------|------|
| `edge_list_tabs` | 列出所有标签页 | - |
| `edge_switch_tab` | 切换到指定标签页 | `index` |
| `edge_new_tab` | 新建标签页 | `url` (可选) |
| `edge_close_tab` | 关闭当前标签页 | - |
| `edge_find_tab` | 按标题查找标签页 | `keyword` |

### 元素操作

| 工具 | 描述 | 参数 |
|------|------|------|
| `edge_click` | 点击元素 | `selector`, `by` |
| `edge_input` | 输入文本 | `selector`, `text`, `by`, `clear` |
| `edge_get_text` | 获取元素文本 | `selector`, `by` |
| `edge_get_attribute` | 获取元素属性 | `selector`, `attr`, `by` |
| `edge_wait_element` | 等待元素出现 | `selector`, `by`, `timeout` |

### 定位方式

`by` 参数支持以下定位方式：
- `id` - ID 定位
- `name` - name 属性
- `xpath` - XPath 定位
- `css` - CSS 选择器（默认）
- `class` - class 名称
- `link_text` - 链接文本
- `partial_link_text` - 部分链接文本

## 在 Claude Code 中使用

### 方式一：直接运行 MCP 服务器

1. 在 `settings.local.json` 中添加配置：

```json
{
  "mcpServers": {
    "edge-selenium": {
      "command": "python",
      "args": ["D:/claude_code/edge-selenium/mcp_server.py"]
    }
  }
}
```

2. 重启 Claude Code

3. 使用示例：

```
# 启动 Edge 并访问百度
edge_navigate url="https://www.baidu.com"

# 获取当前页面信息
edge_page_info

# 列出所有标签页
edge_list_tabs

# 点击元素
edge_click selector="#su" by="css"

# 输入文本
edge_input selector="#kw" text="Hello" by="css"
```

### 方式二：使用 Playwright CLI

```bash
npx @anthropic-ai/playwright-cli edge-selenium
```

## 模块结构

```
edge-selenium/
├── core.py          # 核心功能（启动、关闭、连接）
├── page.py          # 页面操作
├── tabs.py          # 标签页操作
├── elements.py      # 元素操作
├── mcp_server.py    # MCP 服务器
├── edge_selenium.py # CLI 入口
└── README.md
```

## CLI 使用

除了 MCP，也可以直接使用 `edge_selenium.py`：

```bash
# 访问网页（自动启动）
python edge_selenium.py -u "https://www.baidu.com"

# 列出标签页
python edge_selenium.py -l

# 查找标签页
python edge_selenium.py -t "百度"
```

## 注意事项

1. **扩展保留**：使用 `--remote-debugging-port=9222` 启动 Edge 可以保留扩展
2. **端口占用**：确保 9222 端口未被占用
3. **浏览器关闭**：操作完成后浏览器保持打开状态

## 常见问题

### Q: 为什么 Chrome 扩展会丢失？
A: Chrome 调试模式必须指定 `--user-data-dir`，会创建新实例导致扩展丢失。Edge 没有这个问题。

### Q: 端口被占用怎么办？
A: 关闭占用 9222 端口的程序，或修改 `core.py` 中的 `DEBUG_PORT`。

### Q: MCP 连接失败怎么办？
A: 确保 Edge 调试模式已启动，可访问 `http://localhost:9222/json` 验证。

## 更新日志

### v1.0.0
- 初始版本
- 模块化设计
- 16 个 MCP 工具

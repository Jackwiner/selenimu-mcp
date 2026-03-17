# Edge Selenium MCP 扩展计划

## 当前状态
- 已实现基础功能：自动启动 Edge、导航、获取页面信息
- 问题：功能混在一起，需要拆分

## 功能拆分方案

### 1. 核心模块 (core.py)
```
- is_browser_running()     # 检查浏览器是否运行
- start_edge()             # 启动 Edge 调试模式
- stop_edge()              # 关闭 Edge
- get_tabs()               # 获取所有标签页
- attach_to_browser()     # 连接浏览器
```

### 2. 页面操作模块 (page.py)
```
- navigate(url)            # 导航到 URL
- get_page_info()          # 获取当前页面信息
- execute_script(js)       # 执行 JavaScript
- take_screenshot()        # 截图
- get_page_source()        # 获取页面源码
```

### 3. 标签页操作模块 (tabs.py)
```
- list_tabs()              # 列出所有标签页
- switch_to_tab(index)     # 切换到指定标签页
- find_tab_by_title()      # 按标题查找标签页
- close_tab()              # 关闭当前标签页
- new_tab(url)            # 新建标签页
```

### 4. 元素操作模块 (elements.py)
```
- click(selector, by)           # 点击元素
- input(selector, text, by)    # 输入文本
- get_text(selector, by)        # 获取元素文本
- get_attribute(selector, attr, by)  # 获取元素属性
- wait_element(selector, by, timeout) # 等待元素出现
```

**支持的定位方式 (by)**：
- `id`, `name`, `xpath`, `css`, `class`, `link_text`, `partial_link_text`

## MCP 工具设计

### 浏览器控制
| 工具名 | 功能 | 参数 |
|--------|------|------|
| edge_start | 启动 Edge | auto_start (可选) |
| edge_stop | 关闭 Edge | - |

### 页面操作
| 工具名 | 功能 | 参数 |
|--------|------|------|
| edge_navigate | 导航 | url |
| edge_page_info | 获取页面信息 | - |
| edge_screenshot | 截图 | path (可选) |
| edge_execute_script | 执行脚本 | script |
| edge_get_source | 获取页面源码 | - |

### 标签页操作
| 工具名 | 功能 | 参数 |
|--------|------|------|
| edge_list_tabs | 列出标签页 | - |
| edge_switch_tab | 切换标签页 | index |
| edge_new_tab | 新建标签页 | url (可选) |
| edge_close_tab | 关闭当前标签页 | - |

### 元素操作
| 工具名 | 功能 | 参数 |
|--------|------|------|
| edge_click | 点击元素 | selector, by |
| edge_input | 输入文本 | selector, text, by |
| edge_get_text | 获取文本 | selector, by |
| edge_get_attribute | 获取属性 | selector, attr, by |
| edge_wait_element | 等待元素 | selector, by, timeout |

## 文件结构
```
edge-selenium/
├── __init__.py
├── core.py          # 核心功能
├── page.py          # 页面操作
├── tabs.py          # 标签页操作
├── elements.py      # 元素操作
├── mcp_server.py   # MCP 服务器
├── edge_selenium.py # CLI 入口
└── README.md
```

## 实施步骤
1. 创建 core.py - 实现核心函数
2. 创建 page.py - 实现页面操作
3. 创建 tabs.py - 实现标签页操作
4. 创建 elements.py - 实现元素操作
5. 重构 mcp_server.py - 使用新模块
6. 测试所有 MCP 工具

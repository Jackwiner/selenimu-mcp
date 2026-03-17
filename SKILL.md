# Edge Selenium

Control Microsoft Edge browser with Selenium via MCP protocol. Supports page navigation, tab management, element operations, and keeps browser extensions.

## Usage

```bash
python mcp_server.py
```

## MCP Tools

- edge_start - Start Edge browser
- edge_stop - Close Edge browser
- edge_navigate - Navigate to URL
- edge_page_info - Get page info
- edge_list_tabs - List all tabs
- edge_switch_tab - Switch to tab
- edge_click - Click element
- edge_input - Input text
- edge_get_text - Get element text
- edge_execute_script - Execute JavaScript

## Requirements

```bash
pip install selenium mcp
```

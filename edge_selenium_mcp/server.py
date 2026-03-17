# Edge Selenium MCP Server
# 使用模块化设计

import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import TextContent, ImageContent, Tool
import json

# 导入模块
from .core import (
    is_browser_running, start_edge, stop_edge,
    get_tabs, get_driver, close_driver, switch_to_tab as core_switch
)
from . import page
from . import tabs
from . import elements

app = Server("edge-selenium")


@app.list_tools()
async def list_tools():
    """列出所有可用工具"""
    return [
        # 浏览器控制
        Tool(
            name="edge_start",
            description="启动 Edge 浏览器（调试模式）",
            inputSchema={
                "type": "object",
                "properties": {
                    "auto_start": {"type": "boolean", "description": "是否自动启动，默认 true"}
                }
            }
        ),
        Tool(
            name="edge_stop",
            description="关闭 Edge 浏览器",
            inputSchema={"type": "object", "properties": {}}
        ),

        # 页面操作
        Tool(
            name="edge_navigate",
            description="导航到指定 URL",
            inputSchema={
                "type": "object",
                "properties": {
                    "url": {"type": "string", "description": "要访问的 URL"},
                    "tab_index": {"type": "number", "description": "可选：切换到指定标签页再导航"}
                },
                "required": ["url"]
            }
        ),
        Tool(
            name="edge_page_info",
            description="获取当前页面信息（标题和 URL）",
            inputSchema={"type": "object", "properties": {}}
        ),
        Tool(
            name="edge_get_source",
            description="获取当前页面源码",
            inputSchema={"type": "object", "properties": {}}
        ),
        Tool(
            name="edge_screenshot",
            description="截图",
            inputSchema={
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "可选：保存路径，不填则返回 base64"}
                }
            }
        ),
        Tool(
            name="edge_execute_script",
            description="执行 JavaScript 代码",
            inputSchema={
                "type": "object",
                "properties": {
                    "script": {"type": "string", "description": "要执行的 JavaScript 代码"}
                },
                "required": ["script"]
            }
        ),

        # 标签页操作
        Tool(
            name="edge_list_tabs",
            description="列出所有标签页",
            inputSchema={"type": "object", "properties": {}}
        ),
        Tool(
            name="edge_switch_tab",
            description="切换到指定标签页",
            inputSchema={
                "type": "object",
                "properties": {
                    "index": {"type": "number", "description": "标签页索引（从 0 开始）"}
                },
                "required": ["index"]
            }
        ),
        Tool(
            name="edge_new_tab",
            description="新建标签页",
            inputSchema={
                "type": "object",
                "properties": {
                    "url": {"type": "string", "description": "可选：要访问的 URL"}
                }
            }
        ),
        Tool(
            name="edge_close_tab",
            description="关闭当前标签页",
            inputSchema={"type": "object", "properties": {}}
        ),
        Tool(
            name="edge_find_tab",
            description="按标题查找标签页",
            inputSchema={
                "type": "object",
                "properties": {
                    "keyword": {"type": "string", "description": "标题关键词"}
                },
                "required": ["keyword"]
            }
        ),

        # 元素操作
        Tool(
            name="edge_click",
            description="点击元素",
            inputSchema={
                "type": "object",
                "properties": {
                    "selector": {"type": "string", "description": "元素选择器"},
                    "by": {"type": "string", "description": "定位方式: id, name, xpath, css, class"}
                },
                "required": ["selector"]
            }
        ),
        Tool(
            name="edge_input",
            description="输入文本",
            inputSchema={
                "type": "object",
                "properties": {
                    "selector": {"type": "string", "description": "元素选择器"},
                    "text": {"type": "string", "description": "要输入的文本"},
                    "by": {"type": "string", "description": "定位方式"},
                    "clear": {"type": "boolean", "description": "是否先清空，默认 true"}
                },
                "required": ["selector", "text"]
            }
        ),
        Tool(
            name="edge_get_text",
            description="获取元素文本",
            inputSchema={
                "type": "object",
                "properties": {
                    "selector": {"type": "string", "description": "元素选择器"},
                    "by": {"type": "string", "description": "定位方式"}
                },
                "required": ["selector"]
            }
        ),
        Tool(
            name="edge_get_attribute",
            description="获取元素属性",
            inputSchema={
                "type": "object",
                "properties": {
                    "selector": {"type": "string", "description": "元素选择器"},
                    "attr": {"type": "string", "description": "属性名"},
                    "by": {"type": "string", "description": "定位方式"}
                },
                "required": ["selector", "attr"]
            }
        ),
        Tool(
            name="edge_wait_element",
            description="等待元素出现",
            inputSchema={
                "type": "object",
                "properties": {
                    "selector": {"type": "string", "description": "元素选择器"},
                    "by": {"type": "string", "description": "定位方式"},
                    "timeout": {"type": "number", "description": "超时时间（秒），默认 10"}
                },
                "required": ["selector"]
            }
        )
    ]


def format_result(success, data):
    """格式化返回结果"""
    if isinstance(data, dict):
        text = json.dumps(data, ensure_ascii=False, indent=2)
    elif isinstance(data, list):
        text = json.dumps(data, ensure_ascii=False, indent=2)
    else:
        text = str(data)

    return [TextContent(type="text", text=text)]


@app.call_tool()
async def call_tool(name: str, arguments: dict | None):
    """调用工具"""
    args = arguments or {}

    try:
        # 浏览器控制
        if name == "edge_start":
            auto_start = args.get("auto_start", True)
            if auto_start:
                success, msg = start_edge()
            else:
                if is_browser_running():
                    return format_result(True, "Edge 已在运行")
                else:
                    return format_result(False, "Edge 未运行")
            return format_result(success, msg)

        elif name == "edge_stop":
            success, msg = stop_edge()
            close_driver()
            return format_result(success, msg)

        # 页面操作
        elif name == "edge_navigate":
            url = args.get("url")
            tab_index = args.get("tab_index")
            success, msg = page.navigate(url, tab_index)
            return format_result(success, msg)

        elif name == "edge_page_info":
            success, info = page.get_page_info()
            return format_result(success, info)

        elif name == "edge_get_source":
            success, source = page.get_page_source()
            return format_result(success, source)

        elif name == "edge_screenshot":
            path = args.get("path")
            success, result = page.take_screenshot(path)
            if path:
                return format_result(success, result)
            else:
                # 返回 base64 图片
                return [ImageContent(type="image", data=result["data"], mime="image/png")]

        elif name == "edge_execute_script":
            script = args.get("script")
            success, result = page.execute_script(script)
            return format_result(success, result)

        # 标签页操作
        elif name == "edge_list_tabs":
            success, result = tabs.list_tabs()
            return format_result(success, result)

        elif name == "edge_switch_tab":
            index = args.get("index")
            success, msg = tabs.switch_to_tab(index)
            return format_result(success, msg)

        elif name == "edge_new_tab":
            url = args.get("url")
            success, msg = tabs.new_tab(url)
            return format_result(success, msg)

        elif name == "edge_close_tab":
            success, msg = tabs.close_tab()
            return format_result(success, msg)

        elif name == "edge_find_tab":
            keyword = args.get("keyword")
            success, result = tabs.find_tab_by_title(keyword)
            return format_result(success, result)

        # 元素操作
        elif name == "edge_click":
            selector = args.get("selector")
            by = args.get("by", "css")
            success, msg = elements.click(selector, by)
            return format_result(success, msg)

        elif name == "edge_input":
            selector = args.get("selector")
            text = args.get("text")
            by = args.get("by", "css")
            clear = args.get("clear", True)
            success, msg = elements.input_text(selector, text, by, clear)
            return format_result(success, msg)

        elif name == "edge_get_text":
            selector = args.get("selector")
            by = args.get("by", "css")
            success, result = elements.get_text(selector, by)
            return format_result(success, result)

        elif name == "edge_get_attribute":
            selector = args.get("selector")
            attr = args.get("attr")
            by = args.get("by", "css")
            success, result = elements.get_attribute(selector, attr, by)
            return format_result(success, result)

        elif name == "edge_wait_element":
            selector = args.get("selector")
            by = args.get("by", "css")
            timeout = args.get("timeout", 10)
            success, msg = elements.wait_element(selector, by, timeout)
            return format_result(success, msg)

        else:
            return format_result(False, f"未知工具: {name}")

    except Exception as e:
        import traceback
        traceback.print_exc()
        return format_result(False, f"错误: {str(e)}")


async def run_server():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


def main():
    """入口点函数"""
    import asyncio
    asyncio.run(run_server())


if __name__ == "__main__":
    main()

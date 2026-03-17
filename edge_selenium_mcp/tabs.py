# Edge Selenium 标签页操作模块

from .core import get_driver, get_tabs


def list_tabs():
    """列出所有标签页"""
    tabs = get_tabs()

    if not tabs:
        return True, "没有打开的标签页"

    result = []
    for i, tab in enumerate(tabs):
        result.append({
            "index": i,
            "title": tab.get("title", "无标题"),
            "url": tab.get("url", "")
        })

    return True, result


def switch_to_tab(index):
    """切换到指定标签页"""
    driver = get_driver()
    handles = driver.window_handles

    if index < 0 or index >= len(handles):
        return False, f"无效的标签页索引: {index} (共 {len(handles)} 个)"

    driver.switch_to.window(handles[index])
    return True, f"已切换到标签页 {index + 1}\n标题: {driver.title}\nURL: {driver.current_url}"


def new_tab(url=None):
    """新建标签页"""
    driver = get_driver()

    # 使用 JavaScript 新建标签页
    if url:
        script = f"window.open('{url}')"
    else:
        script = "window.open()"

    driver.execute_script(script)

    # 切换到新标签页
    handles = driver.window_handles
    driver.switch_to.window(handles[-1])

    if url:
        return True, f"已新建标签页并访问: {url}"
    return True, "已新建空白标签页"


def close_tab():
    """关闭当前标签页"""
    driver = get_driver()
    handles = driver.window_handles

    if len(handles) <= 1:
        return False, "无法关闭最后一个标签页"

    driver.close()

    # 切换到最后一个标签页
    handles = driver.window_handles
    driver.switch_to.window(handles[-1])

    return True, "已关闭当前标签页"


def find_tab_by_title(keyword):
    """按标题查找标签页"""
    tabs = get_tabs()
    keyword = keyword.lower()

    for i, tab in enumerate(tabs):
        title = tab.get("title", "").lower()
        if keyword in title:
            return True, {
                "index": i,
                "title": tab.get("title"),
                "url": tab.get("url")
            }

    return False, f"未找到包含 '{keyword}' 的标签页"

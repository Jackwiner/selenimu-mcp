# Edge Selenium 页面操作模块

from .core import get_driver, switch_to_tab
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import base64


def navigate(url, tab_index=None):
    """导航到 URL"""
    # 如果指定了标签页索引，先切换
    if tab_index is not None:
        success, msg = switch_to_tab(tab_index)
        if not success:
            return False, msg

    driver = get_driver()
    driver.get(url)

    # 等待页面加载
    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )
        return True, f"已访问: {url}\n标题: {driver.title}"
    except Exception as e:
        return False, f"页面加载失败: {e}"


def get_page_info():
    """获取当前页面信息"""
    driver = get_driver()
    return True, {
        "title": driver.title,
        "url": driver.current_url
    }


def get_page_source():
    """获取页面源码"""
    driver = get_driver()
    source = driver.page_source
    # 限制返回长度
    if len(source) > 5000:
        source = source[:5000] + "\n... (truncated)"
    return True, source


def take_screenshot(path=None):
    """截图"""
    driver = get_driver()

    if path is None:
        # 返回 base64
        screenshot = driver.get_screenshot_as_base64()
        return True, {"type": "base64", "data": screenshot}
    else:
        driver.get_screenshot_as_file(path)
        return True, f"截图已保存: {path}"


def execute_script(script):
    """执行 JavaScript"""
    driver = get_driver()
    try:
        result = driver.execute_script(script)
        return True, str(result) if result is not None else "执行完成"
    except Exception as e:
        return False, f"执行失败: {e}"

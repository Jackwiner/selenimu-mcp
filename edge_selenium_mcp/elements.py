# Edge Selenium 元素操作模块

from .core import get_driver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

# 定位方式映射
BY_MAP = {
    "id": By.ID,
    "name": By.NAME,
    "xpath": By.XPATH,
    "css": By.CSS_SELECTOR,
    "class": By.CLASS_NAME,
    "class_name": By.CLASS_NAME,
    "tag": By.TAG_NAME,
    "tag_name": By.TAG_NAME,
    "link_text": By.LINK_TEXT,
    "partial_link_text": By.PARTIAL_LINK_TEXT
}


def get_by(selector_type):
    """获取定位方式"""
    return BY_MAP.get(selector_type.lower(), By.CSS_SELECTOR)


def find_element(selector, by="css"):
    """查找元素"""
    driver = get_driver()
    by_type = get_by(by)

    try:
        element = driver.find_element(by_type, selector)
        return True, element
    except NoSuchElementException:
        return False, f"未找到元素: {selector}"


def click(selector, by="css"):
    """点击元素"""
    success, result = find_element(selector, by)
    if not success:
        return False, result

    try:
        result.click()
        return True, f"已点击: {selector}"
    except Exception as e:
        return False, f"点击失败: {e}"


def input_text(selector, text, by="css", clear=True):
    """输入文本"""
    success, result = find_element(selector, by)
    if not success:
        return False, result

    try:
        if clear:
            result.clear()
        result.send_keys(text)
        return True, f"已输入: {text[:20]}..." if len(text) > 20 else f"已输入: {text}"
    except Exception as e:
        return False, f"输入失败: {e}"


def get_text(selector, by="css"):
    """获取元素文本"""
    success, result = find_element(selector, by)
    if not success:
        return False, result

    try:
        text = result.text
        return True, text if text else "元素无文本"
    except Exception as e:
        return False, f"获取文本失败: {e}"


def get_attribute(selector, attr, by="css"):
    """获取元素属性"""
    success, result = find_element(selector, by)
    if not success:
        return False, result

    try:
        value = result.get_attribute(attr)
        return True, value if value else "无此属性"
    except Exception as e:
        return False, f"获取属性失败: {e}"


def wait_element(selector, by="css", timeout=10):
    """等待元素出现"""
    driver = get_driver()
    by_type = get_by(by)

    try:
        element = WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((by_type, selector))
        )
        return True, "元素已出现"
    except TimeoutException:
        return False, f"等待超时，元素未出现: {selector}"


def wait_clickable(selector, by="css", timeout=10):
    """等待元素可点击"""
    driver = get_driver()
    by_type = get_by(by)

    try:
        element = WebDriverWait(driver, timeout).until(
            EC.element_to_be_clickable((by_type, selector))
        )
        return True, "元素可点击"
    except TimeoutException:
        return False, f"等待超时，元素不可点击: {selector}"

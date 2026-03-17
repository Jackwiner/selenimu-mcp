# Edge Selenium 核心模块

import subprocess
import requests
import time
import os

# 配置
DEBUG_PORT = 9222
EDGE_EXE_PATH = r"C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"

# Selenium 相关（延迟导入，避免全局导入问题）
_driver = None


def is_browser_running():
    """检查浏览器是否已通过调试端口运行"""
    try:
        response = requests.get(f"http://localhost:{DEBUG_PORT}/json", timeout=2)
        return response.status_code == 200
    except:
        return False


def start_edge():
    """启动 Edge 调试模式"""
    if is_browser_running():
        return True, "Edge 已在运行"

    try:
        subprocess.Popen(
            [EDGE_EXE_PATH, f"--remote-debugging-port={DEBUG_PORT}"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        # 等待启动
        for i in range(10):
            time.sleep(1)
            if is_browser_running():
                return True, "Edge 已启动"
        return False, "Edge 启动超时"
    except Exception as e:
        return False, f"启动失败: {e}"


def stop_edge():
    """关闭 Edge"""
    try:
        subprocess.run(["taskkill", "/F", "/IM", "msedge.exe"],
                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True, "Edge 已关闭"
    except Exception as e:
        return False, f"关闭失败: {e}"


def get_tabs():
    """获取所有标签页"""
    try:
        response = requests.get(f"http://localhost:{DEBUG_PORT}/json", timeout=2)
        return response.json()
    except:
        return []


def get_driver():
    """获取或创建 WebDriver"""
    global _driver
    if _driver is None:
        from selenium import webdriver
        from selenium.webdriver.edge.options import Options

        options = Options()
        options.debugger_address = f"localhost:{DEBUG_PORT}"
        _driver = webdriver.Edge(options=options)

    return _driver


def close_driver():
    """关闭 WebDriver"""
    global _driver
    if _driver:
        try:
            _driver.quit()
        except:
            pass
        _driver = None


def switch_to_tab(index):
    """切换到指定标签页"""
    driver = get_driver()
    handles = driver.window_handles
    if 0 <= index < len(handles):
        driver.switch_to.window(handles[index])
        return True, f"已切换到标签页 {index + 1}"
    return False, f"无效的标签页索引: {index}"

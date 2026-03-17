# Edge Selenium Script
# 使用 Edge 调试模式接管浏览器，保留扩展
# 支持自动启动浏览器

import sys
import io
import subprocess
import json
import requests
import os

# 解决 Windows 控制台乱码问题
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import argparse

# 调试端口
DEBUG_PORT = 9222

# Edge 可执行文件路径
EDGE_EXE_PATH = r"C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"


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
        print("Edge 已在调试端口运行")
        return True

    print("启动 Edge 调试模式...")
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
                print("Edge 已启动")
                return True
        print("Edge 启动超时")
        return False
    except Exception as e:
        print(f"启动 Edge 失败: {e}")
        return False


def attach_to_browser():
    """连接到已运行的 Edge"""
    options = Options()
    options.debugger_address = f"localhost:{DEBUG_PORT}"

    driver = webdriver.Edge(options=options)
    return driver


def get_tabs():
    """获取所有标签页"""
    try:
        response = requests.get(f"http://localhost:{DEBUG_PORT}/json", timeout=2)
        return response.json()
    except:
        return []


def main():
    parser = argparse.ArgumentParser(description="Edge Selenium 脚本")
    parser.add_argument("--url", "-u", default="", help="要访问的 URL")
    parser.add_argument("--auto-start", "-a", action="store_true", help="自动启动 Edge")
    parser.add_argument("--no-start", "-n", action="store_true", help="不自动启动，仅连接")
    parser.add_argument("--list-tabs", "-l", action="store_true", help="列出所有标签页")
    parser.add_argument("--title", "-t", help="获取指定标题标签页的 URL")

    args = parser.parse_args()

    # 处理参数兼容旧版本
    if args.url:
        target_url = args.url
    else:
        target_url = None

    print("Edge Selenium 脚本")
    print("=" * 40)

    driver = None
    try:
        # 决定是否启动浏览器
        should_start = args.auto_start or (not args.no_start and not is_browser_running())

        if should_start:
            if not start_edge():
                print("无法启动 Edge，退出")
                return
        else:
            if not is_browser_running():
                print("Edge 未运行，请使用 --auto-start 或手动启动")
                return
            print("检测到 Edge 已在调试端口运行")

        # 列出标签页
        if args.list_tabs:
            tabs = get_tabs()
            print("\n当前标签页:")
            for i, tab in enumerate(tabs):
                print(f"  {i+1}. {tab.get('title', '无标题')} - {tab.get('url', '')}")
            return

        # 获取指定标题的 URL
        if args.title:
            tabs = get_tabs()
            for tab in tabs:
                if args.title.lower() in tab.get('title', '').lower():
                    print(f"找到: {tab.get('url', '')}")
                    return
            print("未找到匹配的标签页")
            return

        # 如果没有指定 URL，列出标签页
        if not target_url:
            print("\n可用操作:")
            print("  python chrome_selenium.py -u <URL>    访问指定 URL")
            print("  python chrome_selenium.py -l           列出所有标签页")
            print("  python chrome_selenium.py -t <标题>   查找指定标题的标签页")
            print("\n示例:")
            print('  python chrome_selenium.py -u "https://www.baidu.com"')
            return

        # 连接并操作
        print("\n连接到 Edge...")
        driver = attach_to_browser()

        # 获取所有标签页
        all_tabs = driver.window_handles
        print(f"共有 {len(all_tabs)} 个标签页")

        # 切换到第一个标签页（活动标签页）
        if all_tabs:
            driver.switch_to.window(all_tabs[0])

        # 获取当前窗口信息
        print(f"当前窗口标题: {driver.title}")
        print(f"当前 URL: {driver.current_url}")

        # 访问目标 URL
        print(f"\n访问: {target_url}")
        driver.get(target_url)

        # 等待页面加载
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )

        print("页面加载完成!")
        print(f"页面标题: {driver.title}")

        # 保持浏览器打开
        print("\n操作完成，浏览器保持打开状态")

    except Exception as e:
        print(f"错误: {e}")
        import traceback
        traceback.print_exc()
    finally:
        if driver:
            pass  # 不关闭浏览器


if __name__ == "__main__":
    main()

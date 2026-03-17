# 直接测试 MCP 函数
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# 导入 MCP 服务器的函数
import asyncio
sys.path.insert(0, 'D:/claude_code/edge-selenium')

# 直接测试功能
import subprocess
import requests
from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

DEBUG_PORT = 9222
EDGE_EXE_PATH = r"C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"

def is_browser_running():
    try:
        response = requests.get(f"http://localhost:{DEBUG_PORT}/json", timeout=2)
        return response.status_code == 200
    except:
        return False

def start_edge():
    if is_browser_running():
        print("Edge 已在运行")
        return True
    print("启动 Edge...")
    subprocess.Popen(
        [EDGE_EXE_PATH, f"--remote-debugging-port={DEBUG_PORT}"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    for i in range(10):
        time.sleep(1)
        if is_browser_running():
            print("Edge 已启动")
            return True
    return False

def get_tabs():
    try:
        response = requests.get(f"http://localhost:{DEBUG_PORT}/json", timeout=2)
        return response.json()
    except:
        return []

def attach_to_browser():
    options = Options()
    options.debugger_address = f"localhost:{DEBUG_PORT}"
    return webdriver.Edge(options=options)

print("=" * 50)
print("测试 MCP 功能")
print("=" * 50)

# 测试1: 自动启动 Edge
print("\n[测试1] 自动启动 Edge")
if start_edge():
    print("✓ 启动成功")
else:
    print("✗ 启动失败")

# 测试2: 列出标签页
print("\n[测试2] 列出标签页")
tabs = get_tabs()
print(f"找到 {len(tabs)} 个标签页")
for i, tab in enumerate(tabs):
    print(f"  {i+1}. {tab.get('title', '无标题')}")

# 测试3: 导航到 URL
print("\n[测试3] 导航到百度")
driver = attach_to_browser()
driver.get("https://www.baidu.com")
WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
print(f"页面标题: {driver.title}")
print(f"页面 URL: {driver.current_url}")

# 测试4: 获取页面信息
print("\n[测试4] 获取页面信息")
print(f"标题: {driver.title}")
print(f"URL: {driver.current_url}")

# 测试5: 执行 JavaScript
print("\n[测试5] 执行 JavaScript")
result = driver.execute_script("return document.title")
print(f"执行结果: {result}")

print("\n" + "=" * 50)
print("所有测试完成!")
print("=" * 50)

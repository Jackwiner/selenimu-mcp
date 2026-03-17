# 测试所有 MCP 模块功能
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from core import start_edge, is_browser_running, get_tabs
import page
import tabs
import elements

print("=" * 50)
print("测试 Edge Selenium 模块")
print("=" * 50)

# 测试1: 启动浏览器
print("\n[测试1] 启动浏览器")
success, msg = start_edge()
print(f"结果: {msg}")

# 测试2: 获取标签页
print("\n[测试2] 获取标签页")
tabs_list = get_tabs()
print(f"共有 {len(tabs_list)} 个标签页")

# 测试3: 页面导航
print("\n[测试3] 页面导航")
success, msg = page.navigate("https://www.baidu.com")
print(f"结果: {msg}")

# 测试4: 页面信息
print("\n[测试4] 页面信息")
success, info = page.get_page_info()
print(f"标题: {info['title']}")
print(f"URL: {info['url']}")

# 测试5: 执行脚本
print("\n[测试5] 执行脚本")
success, result = page.execute_script("return document.title")
print(f"结果: {result}")

# 测试6: 列出标签页
print("\n[测试6] 列出标签页")
success, result = tabs.list_tabs()
for t in result[:5]:
    print(f"  {t['index']}: {t['title'][:30]}")

# 测试7: 新建标签页
print("\n[测试7] 新建标签页")
success, msg = tabs.new_tab("https://www.taobao.com")
print(f"结果: {msg}")

# 测试8: 切换标签页
print("\n[测试8] 切换标签页（回到第0个）")
success, msg = tabs.switch_to_tab(0)
print(f"结果: {msg}")

# 测试9: 获取页面信息（验证切换）
print("\n[测试9] 获取页面信息（验证切换）")
success, info = page.get_page_info()
print(f"当前页面: {info['title']}")

# 测试10: 元素操作 - 点击
print("\n[测试10] 元素操作 - 查找输入框")
# 先导航到百度
page.navigate("https://www.baidu.com")
success, result = elements.find_element("#kw", "css")
if success:
    print(f"找到输入框")
else:
    print(f"未找到: {result}")

print("\n" + "=" * 50)
print("所有测试完成!")
print("=" * 50)

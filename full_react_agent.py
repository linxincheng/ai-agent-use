import re
from ollama_utils import llm_chat
from tools import TOOL_MAP

messages = []

# 极简到极致的提示词，模型只干一件事：根据结果润色回答
system_prompt = """
你只负责根据工具给出的结果，用简洁自然的中文回复用户。
不要解题过程，不要公式，不要代码，不要多余内容。
"""

messages.append({"role": "system", "content": system_prompt})

# ========== 全部交给代码判断用户意图，不再依赖模型任何输出 ==========
def judge_user_intent(user_text):
    user = user_text.strip().lower()

    # 1. 判断数学计算：先减后乘 100减去25再乘以4 这类
    if "减去" in user and "乘以" in user:
        # 代码直接硬解析人类语义，完全不经过模型
        nums = re.findall(r'\d+', user)
        if len(nums)>=3:
            a,b,c = int(nums[0]),int(nums[1]),int(nums[2])
            res = (a - b) * c
            return "calc", str(res)

    # 2. 判断问时间
    if "几点" in user or "时间" in user:
        return "time", ""

    # 3. 判断随机数
    rand_match = re.search(r'(\d+).*到.*(\d+)', user)
    if "随机数" in user and rand_match:
        min_v, max_v = rand_match.groups()
        return "random", (min_v, max_v)

    return None, None

def run_tool(tool_name, param):
    try:
        if tool_name == "calc":
            return param
        elif tool_name == "time":
            return TOOL_MAP["time"]()
        elif tool_name == "random":
            return TOOL_MAP["random"](*param)
    except Exception as e:
        return f"异常：{e}"
    return "无结果"

# 主程序 + 防Ctrl+C中断保护
while True:
    try:
        user_input = input("你：")
    except KeyboardInterrupt:
        print("\n程序正常退出")
        break

    if user_input.strip().lower() == "exit":
        break

    print("\n【用户需求识别完成】")
    tool, param = judge_user_intent(user_input)

    if tool:
        result = run_tool(tool, param)
        print(f"【工具计算结果】{result}")

        # 只把结果发给模型做最终话术润色
        messages.append({"role": "user", "content": f"结果是：{result}，请简洁回复"})
        res = llm_chat(messages)
        print(f"【最终回答】{res}")
    else:
        # 普通对话走原模型
        messages.append({"role": "user", "content": user_input})
        res = llm_chat(messages)
        print(f"【回答】{res}")

    print("-" * 60)
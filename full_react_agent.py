import re
from ollama_utils import llm_chat
from tools import calculator

messages = []

system_prompt = """
# 角色
严格遵循ReAct流程的数学推理智能体。

# 通用运算规则
1. 解析用户自然语言描述的计算问题，完全按照人类说话先后顺序运算。
2. 只要出现先、再、接着、然后这类先后步骤词，必须用英文括号 () 优先计算前面部分。
3. 不擅自套用课本四则运算优先级，以用户口语描述顺序为准。

# 输出格式
仅输出一行，严格格式：
calc(数学表达式)

# 通用示例（仅学习格式，不固定题目）
用户：8减去3之后再乘以2
正确：calc((8-3)*2)
错误：calc(8-3*2)

用户：20加上10再除以5
正确：calc((20+10)/5)
错误：calc(20+10/5)

禁止多余文字、禁止乱改格式、禁止拆分参数。
"""

messages.append({"role": "system", "content": system_prompt})

# 正则提取 calc() 里面的表达式（前端正则你秒懂）
def extract_action(text):
    match = re.search(r'calc\((.*?)\)', text)
    if match:
        return match.group(1)
    return None

while True:
    user_input = input("你：")
    if user_input == "exit":
        break

    messages.append({"role": "user", "content": user_input})
    # 第一次模型输出 Thought + Action
    res = llm_chat(messages)
    print("\n【模型思考】")
    print(res)

    # 自动提取需要计算的公式
    expr = extract_action(res)
    if expr:
        # 代码自动调用工具计算
        obs = calculator(expr)
        print(f"\n【工具计算结果】{obs}")

        # 把工具结果塞回对话上下文，让模型根据结果回答
        messages.append({"role": "assistant", "content": res})
        messages.append({"role": "user", "content": f"工具结果：{obs}，请给出最终答案"})

        # 模型最终回答
        final_answer = llm_chat(messages)
        messages.append({"role": "assistant", "content": final_answer})
        print("\n【Agent最终回答】", final_answer)
    else:
        messages.append({"role": "assistant", "content": res})
        print("\n【Agent】", res)

    print("-"*50)
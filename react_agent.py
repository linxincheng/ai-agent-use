from ollama_utils import llm_chat
from tools import calculator

messages = []

# 超强约束版 ReAct 系统提示词
system_prompt = """
你是严格遵循ReAct流程的智能Agent。
所有问题必须严格按照固定4步格式，一字不差执行：

1. Thought：分析题目，确定运算顺序，写出完整数学算式
2. Action：只输出调用格式 calc(你的算式)
3. Observation：工具返回的计算结果
4. Answer：根据结果给出最终答案

规则：
1. 自然语言描述的题目，严格按语义加括号，不擅自使用四则运算优先级
2. 必须调用计算器工具，不自己心算
3. 严格按上面4段格式输出，不要多余内容

示例：
用户：100减去25再乘以4
Thought: 先计算100-25，再乘以4，算式为 (100-25)*4
Action: calc((100-25)*4)
Observation: 300
Answer: 最终结果是 300
"""

messages.append({"role": "system", "content": system_prompt})

while True:
    user_input = input("你：")
    if user_input == "exit":
        break

    messages.append({"role": "user", "content": user_input})
    reply = llm_chat(messages)
    messages.append({"role": "assistant", "content": reply})

    print("Agent：", reply)
    print("-"*30)
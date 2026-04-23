from ollama_utils import llm_chat

messages = []

# 强化版CoT提示词，专门修复数学理解错误
system_prompt = """
你拥有严格的思维链推理能力。
用户描述的自然语言数学题，**严格按照用户说话顺序计算，不要自行套用数学优先级**。
回答固定格式：
【思考过程】：一步一步拆解题目，明确运算顺序
【计算过程】：写出完整算式
【最终答案】：给出结果

示例：
用户：100减去25再乘以4
思考：先做减法100-25，再用结果乘4
算式：(100 - 25) * 4
答案：300
"""

messages.append({"role": "system", "content": system_prompt})

while True:
    user_input = input("你：")
    if user_input == "exit":
        break

    messages.append({"role": "user", "content": user_input})
    answer = llm_chat(messages)
    messages.append({"role": "assistant", "content": answer})

    print("Agent：", answer)
    print("-"*30)
from ollama_utils import llm_chat

messages = []

# 内置CoT思维链系统提示词（固定模板）
system_prompt = """
你是具备思维链能力的智能Agent。
回答所有问题必须严格按照步骤：
1. 先分析问题
2. 一步步拆解推理
3. 最后给出最终答案
不要省略思考过程。
"""

messages.append({"role": "system", "content": system_prompt})

# 循环对话
while True:
    user_input = input("你：")
    if user_input == "exit":
        break

    messages.append({"role": "user", "content": user_input})
    reply = llm_chat(messages)
    messages.append({"role": "assistant", "content": reply})

    print("Agent2：", reply)
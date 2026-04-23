from ollama_utils import llm_chat

# 消息数组，和前端数组一模一样
messages = []

# 循环对话
while True:
    user_input = input("你：")

    # 退出指令
    if user_input == "exit":
        break

    # 存入消息上下文
    messages.append({"role": "user", "content": user_input})

    # 调用本地AI
    reply = llm_chat(messages)

    # AI回复存入上下文
    messages.append({"role": "assistant", "content": reply})

    print("Agent：", reply)
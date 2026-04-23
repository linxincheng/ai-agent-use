import requests

# 本地Ollama固定地址
BASE_URL = "http://localhost:11434/api/chat"

# 统一对话调用函数
def llm_chat(messages):
    response = requests.post(
        BASE_URL,
        json={
            "model": "myagent",
            "messages": messages,
            "stream": False
        }
    )
    data = response.json()
    return data["message"]["content"]
import requests

# 调用本地Ollama
def chat(prompt):
    res = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "myagent",
            "prompt": prompt,
            "stream": False
        }
    )
    return res.json()["response"]

# 测试
print(chat("你好,我最近正在学习ai agent"))
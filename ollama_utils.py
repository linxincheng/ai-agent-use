import requests

BASE_URL = "http://localhost:11434/api/chat"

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
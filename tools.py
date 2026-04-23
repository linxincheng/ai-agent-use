import time
import random

def calculator(expr):
    try:
        expr = expr.replace("×", "*")
        expr = expr.replace("÷", "/")
        expr = expr.replace("（", "(")
        expr = expr.replace("）", ")")
        result = eval(expr)
        return str(result)
    except Exception as e:
        return f"计算错误：{e}"

def get_now_time():
    return time.strftime("%Y-%m-%d %H:%M:%S")

def random_num(min_val, max_val):
    return str(random.randint(int(min_val), int(max_val)))

TOOL_MAP = {
    "calc": calculator,
    "time": get_now_time,
    "random": random_num
}
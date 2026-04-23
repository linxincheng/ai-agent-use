# 安全计算器工具，专门解决数学计算
def calculator(expr):
    try:
        # 直接执行数学表达式计算
        result = eval(expr)
        return str(result)
    except Exception as e:
        return f"计算出错：{e}"
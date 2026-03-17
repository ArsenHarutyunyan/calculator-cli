history = []

def calculate(expr):
    try:
        result = eval(expr)
        history.append(f"{expr} = {result}")
        return result
    except Exception as e:
        return f"Error: {e}"

print("Calculator (type 'history' to see history, 'quit' to exit)")
print("-" * 50)
while True:
    expr = input("> ").strip()
    if expr == "quit":
        break
    elif expr == "history":
        if not history:
            print("No history yet.")
        for h in history:
            print(f"  {h}")
    else:
        print(f"= {calculate(expr)}")

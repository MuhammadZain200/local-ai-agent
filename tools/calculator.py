import re

def contains_math_expression(text):
    pattern = r"^[\d\s\+\-\*\/\(\)\.]+$"
    cleaned_text = text.replace(" ", "")
    return re.match(pattern, cleaned_text) is not None


def calculate(expression: str):
    try:
        # WARNING: eval is unsafe in production, but fine for learning
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Error calculating expression: {e}"

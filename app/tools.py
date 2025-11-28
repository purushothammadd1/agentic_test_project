import math
import re
import requests



class CalculatorTool:
    SAFE_NAMES = {k: getattr(math, k) for k in dir(math) if not k.startswith("_")}
    SAFE_NAMES.update({"abs":abs, "round": round})

@classmethod    
def run(cls, expr: str) -> str:
    if not expr or expr.strip() == "":
        return "No expression provided"
    if re.search(r"[;{}\[\]|`$", expr):
        return "unsafe expression"
    try:
        result = eval(expr, {"__builtins__": {}} , cls.SAFE_NAMES)
        return str(result)
    except Exception as e:
        return f"Calculator error: {e}"

class WebFetchTool:
    @staticmethod
    def run(url: str) -> str:
        try:
            if not (url.startswith("http://") or url.startswith("https://")):
                return "Invalid URL"
            r = requests.get(url, timeout = 6)
            text = r.text
            return text[:1200]
        except Exception as e:
            return f"Fetch error: {e}"
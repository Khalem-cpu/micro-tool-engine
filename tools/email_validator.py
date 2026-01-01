import re
def run(payload):
    return {"valid": bool(re.fullmatch(r"[\w\.-]+@[\w\.-]+\.\w+", payload.get("text","")))}

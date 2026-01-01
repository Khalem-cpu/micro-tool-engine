import re
def run(payload):
    return {"valid": bool(re.fullmatch(r"(?:\d{1,3}\.){3}\d{1,3}", payload.get("text","")))}

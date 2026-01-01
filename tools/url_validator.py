import re
def run(payload):
    return {"valid": bool(re.match(r"https?://", payload.get("text","")))}

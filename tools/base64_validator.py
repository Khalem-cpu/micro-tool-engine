import re
def run(payload):
    return {"valid": bool(re.fullmatch(r"[A-Za-z0-9+/=]+", payload.get("text","")))}

import re
def run(payload):
    return {"numbers": re.findall(r"\d+", payload.get("text",""))}

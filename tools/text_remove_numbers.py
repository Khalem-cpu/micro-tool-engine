import re

def run(payload):
    text = payload.get("text", "")
    return {"result": re.sub(r"\d+", "", text)}
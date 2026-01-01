import re
def run(payload):
    return {"domains": re.findall(r"\b[\w-]+\.(com|net|org|io)\b", payload.get("text",""))}

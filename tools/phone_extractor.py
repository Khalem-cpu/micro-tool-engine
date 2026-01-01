import re
def run(payload):
    return {"phones": re.findall(r"\+?\d[\d\s-]{7,}", payload.get("text",""))}

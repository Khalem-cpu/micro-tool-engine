import re
def run(payload):
    text = payload.get("text","").lower()
    return {"slug": re.sub(r"[^a-z0-9]+","-",text).strip("-")}

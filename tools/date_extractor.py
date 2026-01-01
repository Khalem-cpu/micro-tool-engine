import re
def run(payload):
    return {"dates": re.findall(r"\b\d{4}-\d{2}-\d{2}\b", payload.get("text",""))}

import re
def run(payload):
    return {"ips": re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", payload.get("text",""))}

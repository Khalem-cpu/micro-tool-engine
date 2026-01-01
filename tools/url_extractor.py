import re

def run(payload):
    text = payload.get("text", "")
    urls = re.findall(r"https?://\\S+", text)
    return {"urls": urls}

import re

def run(payload):
    text = payload.get("text", "")
    emails = re.findall(r"[\\w\\.-]+@[\\w\\.-]+", text)
    return {"emails": emails}

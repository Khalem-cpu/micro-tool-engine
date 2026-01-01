import re
def run(payload):
    return {"mentions": re.findall(r"@\w+", payload.get("text",""))}

import re
def run(payload):
    return {"hashtags": re.findall(r"#\w+", payload.get("text",""))}

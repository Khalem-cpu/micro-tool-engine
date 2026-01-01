import re
def run(payload):
    return {"colors": re.findall(r"#(?:[0-9a-fA-F]{3}){1,2}", payload.get("text",""))}

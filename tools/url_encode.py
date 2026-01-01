import urllib.parse
def run(payload):
    return {"result": urllib.parse.quote(payload.get("text",""))}

import urllib.parse
def run(payload):
    return {"result": urllib.parse.unquote(payload.get("text",""))}

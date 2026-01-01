import html
def run(payload):
    return {"result": html.unescape(payload.get("text",""))}

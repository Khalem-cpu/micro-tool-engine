import html
def run(payload):
    return {"result": html.escape(payload.get("text",""))}

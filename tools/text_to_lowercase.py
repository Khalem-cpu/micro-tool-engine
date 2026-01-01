def run(payload):
    text = payload.get("text", "")
    return {"result": text.lower()}

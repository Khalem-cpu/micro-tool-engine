def run(payload):
    text = payload.get("text", "")
    return {"result": " ".join(text.split())}

def run(payload):
    text = payload.get("text", "")
    return {"lines": len(text.splitlines())}

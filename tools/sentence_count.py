def run(payload):
    text = payload.get("text", "")
    return {"sentences": len([s for s in text.split(".") if s.strip()])}

def run(payload):
    text = payload.get("text", "")
    return {"paragraphs": len([p for p in text.split("\n\n") if p.strip()])}

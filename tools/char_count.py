def run(payload):
    text = payload.get("text", "")
    return {
        "characters": len(text)
    }

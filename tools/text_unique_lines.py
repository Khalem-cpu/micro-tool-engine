def run(payload):
    lines = payload.get("text", "").splitlines()
    return {"result": "\n".join(dict.fromkeys(lines))}

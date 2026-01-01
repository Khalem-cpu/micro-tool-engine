def run(payload):
    lines = payload.get("text", "").splitlines()
    return {"result": "\n".join(sorted(lines))}

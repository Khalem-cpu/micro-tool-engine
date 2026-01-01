def run(payload):
    lines = payload.get("text", "").splitlines()
    return {"result": "\n".join(line.strip() for line in lines)}

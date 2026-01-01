def run(payload):
    lines = payload.get("text","").splitlines()
    return {"longest": max(lines, key=len) if lines else ""}

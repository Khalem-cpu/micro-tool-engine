def run(payload):
    lines = [l for l in payload.get("text","").splitlines() if l.strip()]
    return {"shortest": min(lines, key=len) if lines else ""}

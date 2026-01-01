def run(payload):
    lines = payload.get("text", "").splitlines()
    invalid = [l for l in lines if "=" not in l]
    return {"invalid_lines": invalid}

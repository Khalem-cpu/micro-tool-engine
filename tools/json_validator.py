import json

def run(payload):
    try:
        json.loads(payload.get("text", ""))
        return {"valid": True}
    except Exception as e:
        return {"valid": False, "error": str(e)}

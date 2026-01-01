import json
def run(payload):
    return {"result": json.dumps(json.loads(payload.get("text","")), indent=2)}

import base64
def run(payload):
    return {"result": base64.b64decode(payload.get("text","")).decode()}

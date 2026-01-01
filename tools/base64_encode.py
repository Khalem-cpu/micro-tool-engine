import base64
def run(payload):
    return {"result": base64.b64encode(payload.get("text","").encode()).decode()}

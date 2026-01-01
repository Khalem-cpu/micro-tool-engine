import json, csv, io
def run(payload):
    data = json.loads(payload.get("text",""))
    f = io.StringIO()
    writer = csv.DictWriter(f, fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(data)
    return {"csv": f.getvalue()}

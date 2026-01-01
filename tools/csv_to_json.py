import csv, io
def run(payload):
    f = io.StringIO(payload.get("text",""))
    return {"json": list(csv.DictReader(f))}

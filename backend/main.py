import os
import sys

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BACKEND_DIR)

if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

sys.path.append(BACKEND_DIR)



from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from schemas import ToolInput, ToolOutput
from tool_runner import run_tool

app = FastAPI(title="Micro Tool Engine")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/run/{tool_name}", response_model=ToolOutput)
def run(tool_name: str, data: ToolInput, request: Request):
    try:
        result = run_tool(tool_name, data.payload)
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/success")
def payment_success(request: Request):
    ip = request.client.host
    mark_paid(ip)
    return RedirectResponse(url="/")

@app.get("/checkout")
def checkout():
    return {"url": create_checkout()}


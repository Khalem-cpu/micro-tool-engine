import os
import sys
import importlib

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BACKEND_DIR)

if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

TOOLS = {}

TOOLS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "tools"
)

def load_tools():
    for file in os.listdir(TOOLS_DIR):
        if not file.endswith(".py"):
            continue
        if file.startswith("_"):
            continue

        tool_name = file.replace(".py", "")
        module = importlib.import_module(f"tools.{tool_name}")

        if hasattr(module, "run"):
            TOOLS[tool_name] = module.run

load_tools()

def run_tool(name: str, payload: dict):
    if name not in TOOLS:
        raise Exception("Tool not found")
    return TOOLS[name](payload)


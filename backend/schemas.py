from pydantic import BaseModel
from typing import Dict, Any

class ToolInput(BaseModel):
    payload: Dict[str, Any]

class ToolOutput(BaseModel):
    result: Dict[str, Any]

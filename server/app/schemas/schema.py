from pydantic import BaseModel
from typing import Any,Dict

class promptschema(BaseModel):
    prompt_text:str
    schema: Dict[str, Any]
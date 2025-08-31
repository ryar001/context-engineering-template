# models.py
from pydantic import BaseModel

class CodeRequest(BaseModel):
    task: str
    language: str = "python"
    feedback: str | None = None  # Optional feedback

class CodeOutput(BaseModel):
    filename: str
    code: str

class ReviewOutput(BaseModel):
    reviewer: str
    comments: str
    
# from distutils.log import error
# from email import message
# from urllib import response
from pydantic import BaseModel

class ChatRequest(BaseModel):
    message: str
    
class ChatResponse(BaseModel):
    response: str
    tool_used: str | None = None
    error: str | None = None
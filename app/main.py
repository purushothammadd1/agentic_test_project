from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .schemas import ChatRequest, ChatResponse
from .agent import get_agent_response
app = FastAPI(title="Agentic AI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    reply, tool_used = get_agent_response(request.message)
    # If LLM returned an internal error string, report 500
    if reply.startswith("Agent error:"):
        raise HTTPException(status_code=500, detail=reply)
    return {"response": reply, "tool_used": tool_used}

@app.get("/")
def root():
    return {"message": "AI Agent is running "}

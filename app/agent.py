import traceback
from typing import Optional,Tuple

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from .config import OPENAI_API_KEY,MEMORY_SIZE
from .memory import InMemoryMemory
from .tools import CalculatorTool,WebFetchTool

memory = InMemoryMemory(capacity=MEMORY_SIZE)

llm = ChatOpenAI(
    api_key=OPENAI_API_KEY,
    model="gpt-4o-mini",   # required format in new versions
    temperature=0.2
)

def choose_tool(message: str) -> Optional[Tuple[str, str]]:
    m = (message or "").strip()
    if not m:
        return None
    if m.lower().startswith("calc:"):
        return ("calculator", m[len("calc:"):].strip())
    if "calculate" in m.lower():
        parts = m.split("calculate", 1)[1].strip()
        return ("calculator", parts)
    if m.lower().startswith("fetch:"):
        return ("web_fetch", m[len("fetch:"):].strip())
    if m.startswith("http://") or m.startswith("https://"):
        return ("web_fetch", m)
    return None

def build_prompt(user_message: str, memory_entries: list, tool_output: str | None) -> str:
    mem_text = ""
    if memory_entries:
        lines = [f"{e.get('role')}: {e.get('text')}" for e in memory_entries]
        mem_text = "\n".join(lines)
    template = (
        "You are an assistant with access to small tools (calculator, web fetch).\n"
        "Use memory and tool outputs. Be concise and return final answer.\n\n"
        "Memory:\n{memory}\n\n"
        "Tool output:\n{tool}\n\n"
        "User: {user}\n\nAssistant:"
    )
    return template.format(memory=mem_text or "None", tool=tool_output or "None", user=user_message)


def get_agent_response(user_input: str) -> Tuple[str, Optional[str]]:
    try:
        chosen = choose_tool(user_input)
        tool_used = None
        tool_result = None

        if chosen:
            tool_used, tool_input = chosen
            if tool_used == "calculator":
                tool_result = CalculatorTool.run(tool_input)
            elif tool_used == "web_fetch":
                tool_result = WebFetchTool.run(tool_input)

        memory.add_user(user_input)
        prompt_str = build_prompt(user_input, memory.get_memory(), tool_result)

        # Invoke the LLM
        response = llm.invoke(prompt_str)

        # Extract content safely
        content = getattr(response, "content", None)
        if content is None:
            content = str(response)

        memory.add_agent(content)
        return content, tool_used

    except Exception as e:
        tb = traceback.format_exc()
        return f"Agent error: {str(e)}\n{tb}", None
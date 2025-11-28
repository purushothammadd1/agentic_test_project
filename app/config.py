from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MEMORY_SIZE = int(os.getenv("AGENT_MEMORY_SIZE", "6"))
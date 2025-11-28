from collections import deque
from threading import Lock

class InMemoryMemory:
    def __init__(self, capacity: int =6):
        self.capacity = capacity
        self._deque = deque(maxlen= capacity)
        self._lock = Lock()
        
    def add_user(self, text:str):
        with self._lock:
            self._deque.append({"role" : "user", "text" : text})
    
    def add_agent(self, text: str):
        with self._lock:
            self._deque.append({"role" : "agent", "text": text})
    
    def get_memory(self) -> list:
        with self._lock:
            return list(self._deque)
    def clear(self):
        with self._lock:
            self._deque.clear()
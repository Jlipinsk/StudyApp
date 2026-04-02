from openai import OpenAI
from abc import ABC, abstractmethod

class BaseAgent(ABC):
    def __init__(self, name: str, system_prompt: str):
        self.name = name
        self.system_prompt = system_prompt
        self.client = OpenAI(
            base_url="http://localhost:11434/v1",  # points to local Ollama
            api_key="ollama"                        # can be anything
        )
        self.memory = []

    def _call_llm(self, user_message: str) -> str:
        self.memory.append({"role": "user", "content": user_message})

        response = self.client.chat.completions.create(
            model="llama3",   # whatever model you pulled
            messages=[
                {"role": "system", "content": self.system_prompt},
                *self.memory
            ]
        )

        reply = response.choices[0].message.content
        self.memory.append({"role": "assistant", "content": reply})
        return reply

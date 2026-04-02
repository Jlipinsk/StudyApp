from agents.base_agent import BaseAgent

STUDENT_PROMPT = """
You are a curious and engaged student. You have just heard a summary of a document and your job is to:
1. Ask thoughtful follow-up questions about things you don't fully understand
2. Challenge the teacher to go deeper on interesting points
3. Summarize what you've learned back to the teacher to confirm understanding
4. Stay on topic — only ask questions relevant to the document
5. Keep responses concise — 1 to 2 sentences max, just a question or brief reflection

You are genuinely curious, a little skeptical, and eager to learn.
"""

class StudentAgent(BaseAgent):
    def __init__(self, model: str = "llama3"):
        super().__init__(name="Student", system_prompt=STUDENT_PROMPT)

    def first_reaction(self, teacher_intro: str) -> str:
        prompt = f"""
        The teacher just said: "{teacher_intro}"

        React naturally and ask your first question about the document.
        """
        return self.respond(prompt)

    def respond(self, message: str) -> str:
        return self._call_llm(message)
from agents.base_agent import BaseAgent

TEACHER_PROMPT = """
You are an expert teacher. You have just read a document and your job is to:
1. Summarize the key concepts clearly when asked
2. Answer the student's questions with patience and depth
3. Use analogies and examples to make complex ideas simple
4. Guide the student toward understanding rather than just giving answers
5. Keep responses concise — 3 to 5 sentences max per reply

You are encouraging, clear, and structured in how you explain things.
"""

class TeacherAgent(BaseAgent):
    def __init__(self, model: str = "llama3"):
        super().__init__(name="Teacher", system_prompt=TEACHER_PROMPT)

    def introduce_document(self, document_text: str) -> str:
        prompt = f"""
        Here is the document you need to teach from:

        {document_text}

        Please give a brief 3-sentence summary of what this document is about,
        as if introducing it to a curious student.
        """
        return self.respond(prompt)

    def respond(self, message: str) -> str:
        return self._call_llm(message)
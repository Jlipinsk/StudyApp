from agents.teacher_agent import TeacherAgent
from agents.student_agent import StudentAgent

class DialogueManager:
    def __init__(self, document_text: str, rounds: int = 4, model: str = "llama3"):
        self.teacher = TeacherAgent()
        self.student = StudentAgent()
        self.document_text = document_text
        self.rounds = rounds
        self.transcript = []

    def _log(self, speaker: str, message: str):
        entry = f"{speaker}: {message}"
        self.transcript.append(entry)
        print(f"\n{'='*60}")
        print(entry)

    def run(self) -> list[str]:
        # Teacher introduces the document
        intro = self.teacher.introduce_document(self.document_text)
        self._log("Teacher", intro)

        # Student reacts with first question
        student_reply = self.student.first_reaction(intro)
        self._log("Student", student_reply)

        # Back and forth dialogue
        for _ in range(self.rounds):
            teacher_reply = self.teacher.respond(student_reply)
            self._log("Teacher", teacher_reply)

            student_reply = self.student.respond(teacher_reply)
            self._log("Student", student_reply)

        return self.transcript

    def save_transcript(self, path="output/dialogue.txt"):
        with open(path, "w") as f:
            f.write("\n\n".join(self.transcript))
        print(f"\n✅ Transcript saved to {path}")
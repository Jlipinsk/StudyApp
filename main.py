from pdf.pdf_reader import PDFReader
from agents.dialogue_manager import DialogueManager
from agents.teacher_agent import TeacherAgent
from agents.student_agent import StudentAgent
from pipeline import VoiceoverPipeline
from subtitles.generator import SRTGenerator
from subtitles.styles import CinemaStyle
from tqdm import tqdm

# ── Config ────────────────────────────────────────────────────
OLLAMA_MODEL = "llama3"
ROUNDS = 4

# ── Step 1: Load the PDF ──────────────────────────────────────
pdf_path = input("Enter the path to your PDF: ").strip('"')

with tqdm(total=3, desc="Loading PDF", bar_format="{l_bar}{bar}| {n_fmt}/{total_fmt}") as pbar:
    reader = PDFReader(pdf_path)
    pbar.update(1)
    document_text = reader.get_summary_chunk()
    pbar.update(1)
    pbar.set_description("PDF Ready")
    pbar.update(1)

print("PDF loaded\n")

# ── Step 2: Run the teacher/student dialogue ──────────────────
total_steps = (ROUNDS * 2) + 2  # intro + first reaction + all rounds

with tqdm(total=total_steps, desc="Starting dialogue", bar_format="{l_bar}{bar}| {n_fmt}/{total_fmt} steps") as pbar:

    teacher = TeacherAgent(model=OLLAMA_MODEL)
    student = StudentAgent(model=OLLAMA_MODEL)
    transcript = []

    def log(speaker, message):
        transcript.append(f"{speaker}: {message}")
        print(f"\n{'='*60}")
        print(f"{speaker}: {message}")
        pbar.update(1)
        pbar.set_description(f"{speaker} responded")

    # Teacher introduces document
    intro = teacher.introduce_document(document_text)
    log("Teacher", intro)

    # Student reacts
    student_reply = student.first_reaction(intro)
    log("Student", student_reply)

    # Back and forth rounds
    for _ in range(ROUNDS):
        teacher_reply = teacher.respond(student_reply)
        log("Teacher", teacher_reply)

        student_reply = student.respond(teacher_reply)
        log("Student", student_reply)

print("\n Dialogue complete\n")

# ── Save transcript ───────────────────────────────────────────
with tqdm(total=1, desc="Saving transcript", bar_format="{l_bar}{bar}| {n_fmt}/{total_fmt}") as pbar:
    with open("output/dialogue.txt", "w") as f:
        f.write("\n\n".join(transcript))
    pbar.update(1)

print("Transcript saved to output/dialogue.txt\n")

# ── Step 3: Video pipeline ────────────────────────────────────
with tqdm(total=3, desc="Starting video pipeline", bar_format="{l_bar}{bar}| {n_fmt}/{total_fmt}") as pbar:

    pipeline = VoiceoverPipeline(
        video_path="assets/input_video.mp4",
        audio_path="assets/voiceover.wav"
    )
    pbar.update(1)
    pbar.set_description("Mixing audio")

    pipeline.set_subtitle_format(SRTGenerator())
    pipeline.set_style(CinemaStyle())
    pbar.update(1)
    pbar.set_description("Burning subtitles")

    pipeline.run("output/final.mp4")
    pbar.update(1)
    pbar.set_description("Video complete")

print("Done! Check output/final.mp4")
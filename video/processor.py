import subprocess

class VideoProcessor:
    def __init__(self, input_path: str):
        self.input_path = input_path
        self.output_path = None

    def _run_ffmpeg(self, args: list):
        subprocess.run(["ffmpeg"] + args, check=True)

    def save(self, output_path: str):
        self.output_path = output_path
        return self




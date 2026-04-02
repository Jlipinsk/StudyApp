from abc import ABC, abstractmethod

class SubtitleGenerator(ABC):
    @abstractmethod
    def generate(self, segments: list, output_path: str) -> str:
        pass

class SRTGenerator(SubtitleGenerator):
    def generate(self, segments, output_path="subtitles.srt"):
        with open(output_path, "w") as f:
            for i, seg in enumerate(segments, 1):
                f.write(f"{i}\n")
                f.write(f"{self._format_time(seg['start'])} --> {self._format_time(seg['end'])}\n")
                f.write(f"{seg['text'].strip()}\n\n")
        return output_path

    def _format_time(self, seconds):
        h, m = divmod(int(seconds), 3600)
        m, s = divmod(m, 60)
        ms = int((seconds % 1) * 1000)
        return f"{h:02}:{m:02}:{s:02},{ms:03}"

class ASSGenerator(SubtitleGenerator):
    def generate(self, segments, output_path="subtitles.ass"):
        with open(output_path, "w") as f:
            f.write("[Script Info]\nScriptType: v4.00+\n\n")
            f.write("[Events]\nFormat: Start, End, Text\n")
            for seg in segments:
                f.write(f"Dialogue: {self._format_time(seg['start'])},{self._format_time(seg['end'])},{seg['text'].strip()}\n")
        return output_path

    def _format_time(self, seconds):
        h, m = divmod(int(seconds), 3600)
        m, s = divmod(m, 60)
        cs = int((seconds % 1) * 100)
        return f"{h}:{m:02}:{s:02}.{cs:02}"
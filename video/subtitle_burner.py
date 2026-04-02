from video.processor import VideoProcessor
from subtitles.styles import SubtitleStyle

class SubtitleBurner(VideoProcessor):
    def __init__(self, input_path, subtitle_path):
        super().__init__(input_path)
        self.subtitle_path = subtitle_path

    def burn(self, style: str = ""):
        filter_str = f"subtitles={self.subtitle_path}"
        if style:
            filter_str += f":force_style='{style}'"
        self._run_ffmpeg([
            "-i", self.input_path,
            "-vf", filter_str,
            self.output_path
        ])
        return self

def burn_with_style(burner: SubtitleBurner, style: SubtitleStyle):
    burner.burn(style.get_style_string())

## The `__init__.py` Files


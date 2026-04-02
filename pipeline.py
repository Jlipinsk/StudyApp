from transcription.transcriber import AudioTranscriber
from subtitles.generator import SRTGenerator, SubtitleGenerator
from subtitles.styles import CinemaStyle, SubtitleStyle
from video.audio_mixer import AudioMixer
from video.subtitle_burner import SubtitleBurner, burn_with_style

class VoiceoverPipeline:
    def __init__(self, video_path, audio_path, model_size="base"):
        self.transcriber = AudioTranscriber(model_size)
        self.sub_generator = SRTGenerator()
        self.style = CinemaStyle()
        self.video_path = video_path
        self.audio_path = audio_path

    def set_subtitle_format(self, generator: SubtitleGenerator):
        self.sub_generator = generator
        return self

    def set_style(self, style: SubtitleStyle):
        self.style = style
        return self

    def run(self, output_path="output/final.mp4"):
        segments = self.transcriber.transcribe(self.audio_path).get_segments()
        srt_path = self.sub_generator.generate(segments)
        mixed = AudioMixer(self.video_path, self.audio_path)
        mixed.save("temp/temp_video.mp4").mix()
        burner = SubtitleBurner("temp/temp_video.mp4", srt_path)
        burner.save(output_path)
        burn_with_style(burner, self.style)
        print(f"✅ Done: {output_path}")
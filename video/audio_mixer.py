from video.processor import VideoProcessor

class AudioMixer(VideoProcessor):
    def __init__(self, input_path, audio_path):
        super().__init__(input_path)
        self.audio_path = audio_path

    def mix(self):
        self._run_ffmpeg([
            "-i", self.input_path, "-i", self.audio_path,
            "-c:v", "copy", "-map", "0:v:0", "-map", "1:a:0",
            "-shortest", self.output_path
        ])
        return self
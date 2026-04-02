import whisper

class AudioTranscriber:
    def __init__(self, model_size="base"):
        self._model = whisper.load_model(model_size)
        self._result = None

    def transcribe(self, audio_path: str):
        self._result = self._model.transcribe(audio_path, word_timestamps=True)
        return self

    def get_segments(self):
        if not self._result:
            raise ValueError("No transcription yet. Call transcribe() first.")
        return self._result["segments"]
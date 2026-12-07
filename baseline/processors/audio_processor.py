class AudioProcessor:

    def process(self, audio_data: dict) -> dict:

        transcript = audio_data.get(
            "transcript",
            ""
        )

        language = audio_data.get(
            "language",
            "en"
        )

        has_speech = bool(
            transcript.strip()
        )

        return {
            "modality": "audio",
            "processor": "speech",
            "available": True,
            "transcript": transcript,
            "language": language,
            "has_speech": has_speech
        }
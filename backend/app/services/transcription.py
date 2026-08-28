from functools import lru_cache

from faster_whisper import WhisperModel


@lru_cache(maxsize=1)
def get_transcription_model() -> WhisperModel:
    return WhisperModel(
        "base",
        device="cpu",
        compute_type="int8",
    )


def transcribe_video(video_path: str) -> str:
    model = get_transcription_model()

    segments, _ = model.transcribe(
        video_path,
        beam_size=5,
    )

    transcript = " ".join(
        segment.text.strip()
        for segment in segments
        if segment.text.strip()
    )

    return transcript.strip()
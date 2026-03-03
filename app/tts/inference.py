from app.tts.model_loader import TTSModelLoader
from app.config import SPEAKER_MAP
from app.utils.audio_utils import save_audio

def generate_speech(text: str, language: str, speaker: str, apply_text_norm: bool = False):
    
    model = TTSModelLoader.get_model()

    if speaker not in SPEAKER_MAP:
        raise ValueError(f"Speaker must be one of {list(SPEAKER_MAP.keys())}")

    speaker_index = SPEAKER_MAP[speaker]

    audio, audio_len = model.do_tts(
        text,
        language=language,
        apply_TN=apply_text_norm,
        speaker_index=speaker_index
    )

    audio_np = audio[0, :audio_len[0]].cpu().numpy()

    file_path = save_audio(audio_np, model.sample_rate)

    return file_path
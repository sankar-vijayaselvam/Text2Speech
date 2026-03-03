import soundfile as sf
import os
from datetime import datetime
from app.config import OUTPUT_DIR

def save_audio(audio_np, sample_rate):
    filename = f"tts_{datetime.now().strftime('%Y%m%d_%H%M%S')}.wav"
    file_path = os.path.join(OUTPUT_DIR, filename)

    sf.write(file_path, audio_np, sample_rate)
    return file_path
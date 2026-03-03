from nemo.collections.tts.models import MagpieTTSModel
from app.config import MODEL_NAME

class TTSModelLoader:
    _model = None

    @classmethod
    def get_model(cls):
        if cls._model is None:
            print("Loading MagpieTTS model...")
            cls._model = MagpieTTSModel.from_pretrained(MODEL_NAME)
            print("Model loaded successfully!")
        return cls._model
from app.tts.inference import generate_speech

if __name__ == "__main__":
    text = "Hello world! This is a production ready Magpie TTS project."
    language = "en"
    speaker = "Sofia"

    output_path = generate_speech(text, language, speaker)

    print(f"Speech generated successfully: {output_path}")
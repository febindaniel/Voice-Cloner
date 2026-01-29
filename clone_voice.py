from TTS.api import TTS

MODEL_NAME = "tts_models/multilingual/multi-dataset/your_tts"

# Load once
tts = TTS(MODEL_NAME)

def clone_and_speak(
    text,
    ref_audio_path="my_voice.wav",
    out_path="output.wav"
):
    tts.tts_to_file(
        text=text,
        speaker_wav=ref_audio_path,  # your recorded voice (accent source)
        language="en",               # speaking English
        speed=0.85,                  # a bit slower, adjust if needed
        file_path=out_path
    )
    print(f"Saved: {out_path}")

if __name__ == "__main__":
    clone_and_speak(
        "I don’t know if anyone has ever told you this properly, but you deserve to hear it. You are one of the most amazing people I’ve ever come across, and I mean that with complete honesty. There is something so rare about you… something that not everyone has. It’s the way you treat people, the way you speak, the way you respect others, and the way you make things feel calm even when life is stressful. You don’t try to be someone else — you’re just yourself, and that is already more than enough.",
        ref_audio_path="my_voice.wav",
        out_path="output.wav"
    )

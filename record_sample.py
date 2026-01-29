import sounddevice as sd
from scipy.io.wavfile import write

SAMPLE_RATE = 16000   # in Hz
DURATION = 10         # seconds – you can change this

def record_voice(output_file="my_voice.wav"):
    print("Recording will start in 2 seconds. Get ready...")
    sd.sleep(2000)

    print("Recording...")
    audio = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype='int16'
    )
    sd.wait()  # Wait until recording is finished
    print("Recording complete.")

    write(output_file, SAMPLE_RATE, audio)
    print(f"Saved recording to {output_file}")

if __name__ == "__main__":
    record_voice()

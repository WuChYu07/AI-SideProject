import os

import whisper
from Voice_Assistant.Core.recorder import record_audio
from Voice_Assistant.Core.command_router import handle_command

model = whisper.load_model("base")

language = "en"  # "zh" for Mandarin


def listen(duration):
    audio_path = record_audio(duration=duration)
    try:
        return model.transcribe(audio_path, language=language)["text"].strip()
    finally:
        os.remove(audio_path)


def detect_keywords():
    print("🎧 Stand by...(say 'music' to give a command)")
    while True:
        text = listen(duration=2)
        print(f" Stand by...：{text}")

        if text.lower().startswith("music"):
            print("🎤 Commands mode, Speak command...")
            command_loop()


def command_loop():
    text = listen(duration=3)
    print(f"identifying：{text}")
    handle_command(text)


# main.py

import os
import threading
import queue
from Voice_Assistant_Thread.Commands.music import play, stop_music, next_song
from Voice_Assistant_Thread.Core.recorder import record_audio
import whisper

# Init Whisper
model = whisper.load_model("base")
language = "en"

# Thread-safe Queue for commands
command_queue = queue.Queue()
is_playing = threading.Event()  # if music is playing
loop_mode = threading.Event()       # if loop_mode
play_once_mode = threading.Event()  # if play whole file one time

def listen(duration):
    """Record, transcribe and return lower-case text without the final punctuation."""
    audio_path = record_audio(duration=duration)
    try:
        result = model.transcribe(audio_path, language=language)
    finally:
        os.remove(audio_path)
    return result["text"].strip().lower().rstrip(".!?,")


# 🎧 Voice Recognition Thread
def recognizer_thread():
    print("🎧 Stand by...(say 'music' to start player)")
    while True:
        text = listen(duration=2)
        print(f"🎧 Heard: {text}")

        if "music" in text:
            print("🎤 Entering music command mode...")
            command_loop()


def command_loop():
    while True:
        text = listen(duration=3)
        print(f"🎤 Command: {text}")

        if text in ["exit", "stop listening"]:
            print("🔁 Returning to standby...")
            break
        elif text.startswith("play"):
            command_queue.put("play")
        elif text.startswith("stop") :
            command_queue.put("stop")
        elif text.startswith("next"):
            command_queue.put("next")
        elif text.startswith("end"):
            play_once_mode.set()
            loop_mode.clear()
        elif text.startswith("loop"):
            loop_mode.set()
            play_once_mode.clear()
        else:
            print("❓ Unknown command")


# 🔊 Music Controller Thread
def music_player_thread():
    while True:
        command = command_queue.get()
        if command == "play":
            if not is_playing.is_set():
                is_playing.set()
                print("✅Starting music...")
                play(play_once_mode, loop_mode)
                is_playing.clear()
        elif command == "stop":
            stop_music()
            play_once_mode.clear()
            loop_mode.clear()
            is_playing.clear()
        elif command == "next":
            next_song(play_once_mode, loop_mode)
        command_queue.task_done()


# 🔁 Thread setup
if __name__ == "__main__":
    # Start music controller thread
    threading.Thread(target=music_player_thread, daemon=True).start()

    # Start recognizer
    recognizer_thread()

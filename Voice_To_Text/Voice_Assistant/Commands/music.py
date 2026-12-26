import pygame
import os
import threading
import time
from Voice_Assistant.config import MUSIC_FOLDER

pygame.mixer.init()
current_song = 0
stop_event = threading.Event()
playback_thread = None

def _get_music_files():
    return [f for f in os.listdir(MUSIC_FOLDER) if f.endswith('.mp3')]

def play():
    songs = _get_music_files()
    if not songs:
        print("No Music Files!")
        return

    global current_song
    for i in range(current_song, len(songs)):
        current_song = i
        path = os.path.join(MUSIC_FOLDER, songs[i])
        print(f"Playing: {songs[i]}")
        pygame.mixer.music.load(path)
        pygame.mixer.music.play()

        # Wait for music to finish
        while pygame.mixer.music.get_busy():
            time.sleep(0.2)
        if stop_event.is_set():
            return
    current_song = 0

def next_song():
    songs = _get_music_files()
    global current_song
    if songs:
        _stop_and_wait()
        current_song = (current_song + 1) % len(songs)
        play_music_background()

def _stop_and_wait():
    stop_event.set()
    pygame.mixer.music.stop()
    if playback_thread and playback_thread.is_alive():
        playback_thread.join()

def stop_music():
    _stop_and_wait()
    print("Music stopped!!")

def play_music_background():
    global playback_thread
    if playback_thread and playback_thread.is_alive():
        print("Already playing...")
        return
    stop_event.clear()
    playback_thread = threading.Thread(target=play)
    playback_thread.start()

if __name__ == "__main__":
    play()

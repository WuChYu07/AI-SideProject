from Voice_Assistant.Commands import music

def handle_command(text):
    text = text.strip().lower()
    if text.startswith("music"):
        music.play_music_background()

    elif text.startswith("switch"):
        music.next_song()

    elif text.startswith("stop"):
        music.stop_music()

    else:
        print("⚠️ Cannot identify the command")

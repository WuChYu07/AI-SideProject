# Voice-to-Text Experiments

Small projects from learning speech recognition, mostly with OpenAI Whisper.

| Folder | What it is |
|---|---|
| `Voice_To_Text/Practice/` | Early experiments: transcribing audio files with Whisper (script and Streamlit pages), and microphone input with Google speech recognition |
| `Voice_To_Text/Voice_Assistant/` | Voice-controlled music player |
| `Voice_To_Text/Voice_Assistant_Thread/` | A second version: a command queue and threads, so you stay in command mode and it keeps listening while music plays |

Run from `Voice_To_Text/`:

```bash
pip install -r requirements.txt   # also needs ffmpeg
python -m Voice_Assistant_Thread.main
```

Set `MUSIC_FOLDER` in `Voice_Assistant_Thread/config.py` to a folder with `.mp3` files first.

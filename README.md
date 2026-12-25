# Voice-to-Text Experiments

Small projects from learning speech recognition with OpenAI Whisper.

| Folder | What it is |
|---|---|
| `Voice_To_Text/Practice/` | Early experiments: transcribing audio files and microphone input, with a Streamlit page |
| `Voice_To_Text/Voice_Assistant/` | Voice-controlled music player |
| `Voice_To_Text/Voice_Assistant_Thread/` | The same player with a separate thread, so it keeps listening while music plays |

Run from `Voice_To_Text/`:

```bash
pip install openai-whisper sounddevice wavio pygame
python -m Voice_Assistant_Thread.main
```

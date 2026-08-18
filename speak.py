from gtts import gTTS
import os
import uuid

def speak(text):
    filename = f"/tmp/{uuid.uuid4().hex}.mp3"
    tts = gTTS(text=text, lang='en')
    tts.save(filename)
    os.system(f"mpg123 {filename}")
    os.remove(filename)

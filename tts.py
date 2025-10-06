from gtts import gTTS

text = "Hey how are you"
tts = gTTS(text)
tts.save("output.mp3")

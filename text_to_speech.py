# In the voice of boy
import win32com.client
speaker = win32com.client.Dispatch("SAPI.SpVoice")
names = ["Naitik Gupta","Varun Yadav"]
for item in names:
    print(f"Shoutout to {item}")
    speaker.Speak(f"Shoutout to {item}")

# In the voice of girl[1]
import pyttsx3
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id) #changing index changes voices but ony 0 and 1 are working here
for name in names:
    print(f"Shoutout to {name}")
    engine.say(f"Shout out to {name}")
    engine.runAndWait()
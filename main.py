try:
    import pyttsx3
except ImportError:
    print("Missing dependency! Run: pip install pyttsx3")
    exit()

if __name__== "__main__":
    speechEngine=pyttsx3.init()
    voices = speechEngine.getProperty('voices')

    # List all voices available in pyttsx3 
    # for index,voice in enumerate(voices):
    #     print(index, voice.name, voice.id)

    speechEngine.setProperty('voice', voices[28].id) # set voice
    speechEngine.setProperty('rate', 170) # set speech rate
    speechEngine.setProperty('volume', 1.0) # set volume

    print('Welcome to RoboSpeaker - Created by Vivek Baddi')
    while True:
        x=input('Enter text to speak:')
        if x.lower()=='q':
            speechEngine.say('Exitting')
            break
        speechEngine.say(x)
        speechEngine.runAndWait()
import pyttsx3

# Initialize text-to-speech engine.
engine = pyttsx3.init()

# Configure speech rate.
engine.setProperty('rate', 150)

# Configure volume.
engine.setProperty('volume', 1.0)


def speak_alert(message):
    """
    Speak an alert message using text-to-speech.
    """

    engine.say(message)
    engine.runAndWait()
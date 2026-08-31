import datetime
import subprocess
import sys
import webbrowser

import pyttsx3
import speech_recognition as sr

WAKE_WORDS = ("xernix", "xer nix", "xernix ai")


def speak(text: str) -> None:
    print(f"Xernix: {text}")
    engine = pyttsx3.init()
    engine.setProperty("rate", 175)
    engine.say(text)
    engine.runAndWait()


def listen(recognizer: sr.Recognizer, microphone: sr.Microphone, timeout: float = 5) -> str:
    with microphone as source:
        audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=8)
    try:
        return recognizer.recognize_google(audio).lower().strip()
    except (sr.UnknownValueError, sr.RequestError):
        return ""


def handle_command(command: str) -> bool:
    if not command:
        speak("I didn't catch that.")
        return True

    if any(word in command for word in ("stop", "exit", "quit", "goodbye")):
        speak("Goodbye, Ashwin.")
        return False

    if "time" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"It's {now}.")
        return True

    if "open chrome" in command or "open browser" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening your browser.")
        return True

    if "open notepad" in command:
        subprocess.Popen(["notepad.exe"])
        speak("Opening Notepad.")
        return True

    if "open calculator" in command or "open calc" in command:
        subprocess.Popen(["calc.exe"])
        speak("Opening Calculator.")
        return True

    if "open vscode" in command or "open vs code" in command:
        subprocess.Popen(["code"])
        speak("Opening VS Code.")
        return True

    speak(f"You said: {command}")
    return True


def main() -> None:
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()
    recognizer.dynamic_energy_threshold = True

    with microphone as source:
        print("Calibrating microphone...")
        recognizer.adjust_for_ambient_noise(source, duration=1)

    speak("Xernix is ready. Say Xernix to wake me.")

    while True:
        try:
            heard = listen(recognizer, microphone, timeout=None)
        except sr.WaitTimeoutError:
            continue

        if not heard:
            continue

        if any(wake in heard for wake in WAKE_WORDS):
            speak("Yes, I'm listening.")
            try:
                command = listen(recognizer, microphone, timeout=5)
            except sr.WaitTimeoutError:
                speak("I'm still here. Say Xernix when you're ready.")
                continue

            if not handle_command(command):
                break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nXernix stopped.")
    except OSError as exc:
        print("Microphone error:", exc)
        sys.exit(1)

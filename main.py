import speech_recognition as sr

def main():
    # Initialize recognizer
    r = sr.Recognizer()

    print("--- Speech to Text ---")
    print("1. Speak into microphone")
    print("2. Exit")
    
    choice = input("Select an option (1/2): ")

    if choice == '1':
        with sr.Microphone() as source:
            print("Listening... speak now.")
            # Adjust for ambient noise
            r.adjust_for_ambient_noise(source, duration=1)
            audio = r.listen(source)

            try:
                print("Recognizing...")
                # Using google speech recognition
                text = r.recognize_google(audio)
                print(f"You said: {text}")
            except sr.UnknownValueError:
                print("Google Speech Recognition could not understand audio")
            except sr.RequestError as e:
                print(f"Could not request results from Google Speech Recognition service; {e}")
    else:
        print("Exiting...")

if __name__ == "__main__":
    main()

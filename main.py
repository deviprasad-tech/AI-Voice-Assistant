import speech_recognition as sr
import datetime
import webbrowser
import os

def speech_to_text():

    recognizer = sr.Recognizer()

    print("\n🎤 AI Voice Assistant Started")
    print("Say 'exit' to close the program.\n")

    # 🌍 Language selection
    print("Select Language:")
    print("1. English")
    print("2. Hindi")
    choice = input("Enter choice (1/2): ")

    if choice == "2":
        language = "hi-IN"
    else:
        language = "en-IN"

    while True:
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=1)
                print("\nListening...")
                audio = recognizer.listen(source, timeout=5)

            print("Processing...")
            result = recognizer.recognize_google(audio, language=language, show_all=True)

            if not result:
                print("Could not understand audio.")
                continue

            text = result["alternative"][0]["transcript"]
            confidence = result["alternative"][0].get("confidence", "Not available")

            print("📝 You said:", text)
            print("📊 Confidence:", confidence)

            # Save to file
            with open("output.txt", "a") as file:
                file.write(f"{datetime.datetime.now()} : {text}\n")

            # 🔥 Voice Commands
            command = text.lower()

            if "exit" in command:
                print("👋 Exiting Assistant...")
                break

            elif "open youtube" in command:
                print("Opening YouTube...")
                webbrowser.open("https://www.youtube.com")

            elif "open google" in command:
                print("Opening Google...")
                webbrowser.open("https://www.google.com")

            elif "time" in command:
                current_time = datetime.datetime.now().strftime("%H:%M:%S")
                print("Current Time:", current_time)

            elif "open notepad" in command:
                os.system("notepad")

        except sr.WaitTimeoutError:
            print("You didn’t speak in time.")

        except sr.UnknownValueError:
            print("Could not understand audio.")

        except sr.RequestError:
            print("Internet connection required.")

        except Exception as e:
            print("Unexpected error:", e)


if __name__ == "__main__":
    speech_to_text()
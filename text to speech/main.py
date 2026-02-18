from text_to_speech import text_to_voice
from speech_to_text import voice_to_text

while True:
    print("\n--- TEXT & VOICE CONVERSION ---")
    print("1. Text to Voice")
    print("2. Voice to Text")
    print("3. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        text = input("Enter text: ")
        text_to_voice(text)

    elif choice == "2":
        text = voice_to_text()
        if text:
            text_to_voice(text)

    elif choice == "3":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Please try again.")

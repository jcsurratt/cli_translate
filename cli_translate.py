"""
translator_cli.py

Simple CLI tool:
- Ask user for a target language
- Translate English text into that language using deep_translator
- Use gTTS to generate an MP3 of the translated text
- Play the audio with pygame

Requirements:
    pip install gTTS deep-translator pygame
"""

import os
import time
import pygame
from gtts import gTTS
from deep_translator import GoogleTranslator


# Define supported languages
# Dictionary mapping user choice numbers (strings) to tuples of (language_name, language_code)
# Each key is a string number for easy input validation
# Each value is a tuple: (human-readable name, ISO 639-1 language code for translation/TTS)
LANGUAGES = {
    "1": ("Arabic", "ar"),       # Arabic language
    "2": ("Spanish", "es"),      # Spanish language
    "3": ("French", "fr"),       # French language
    "4": ("German", "de"),       # German language
    "5": ("Russian", "ru"),      # Russian language
    # English (allows TTS without translation)
    "6": ("English (no translation)", "en"),
}


def choose_language():
    """Display language options and return the selected language code."""
    # Display header for language selection
    print("=== Choose a target language ===")
    # Loop through the LANGUAGES dictionary and display each option
    for num, (name, code) in LANGUAGES.items():
        print(f"{num}. {name} [{code}]")

    # Get user's language choice
    choice = input("Enter a number (1-6): ").strip()
    # Extract the language name and code based on user's selection
    language_name, lang_code = LANGUAGES[choice]
    print(f"\nYou selected: {language_name} ({lang_code})\n")
    return lang_code


def init_audio():
    """Initialize pygame mixer."""
    # Initialize the pygame audio mixer for playing sound files
    pygame.mixer.init()
    # Set the volume to maximum (1.0 = 100%)
    pygame.mixer.music.set_volume(1.0)
    print("Audio system initialized.\n")


def translate_text(text, target_lang):
    """Translate the given text into the target language."""
    # Use GoogleTranslator to automatically detect source language and translate to target
    return GoogleTranslator(source="auto", target=target_lang).translate(text)


def text_to_speech_and_play(text, lang, filename="output.mp3"):
    """Generate TTS audio file and play it."""
    # Create a gTTS object with the text and language, slow=False means normal speed
    tts = gTTS(text=text, lang=lang, slow=False)
    # Save the generated audio to an MP3 file
    tts.save(filename)
    # Get the absolute path of the saved file for display
    full_path = os.path.abspath(filename)
    print(f"Saved audio to: {full_path}")

    # Load the MP3 file into pygame mixer
    pygame.mixer.music.load(filename)
    # Start playing the audio
    pygame.mixer.music.play()
    print("Playing audio...")

    # Wait for the audio to finish playing before continuing
    while pygame.mixer.music.get_busy():
        time.sleep(0.1)


def main():
    # Display welcome banner
    print("======================================")
    print("  Simple Translation & TTS CLI Tool   ")
    print("======================================\n")

    # Get the user's target language choice
    target_lang = choose_language()
    # Initialize the audio system for playback
    init_audio()

    # Display usage instructions
    print("Type text to translate and hear it spoken.")
    print("Type 'q' to quit.\n")

    # Main loop - continue until user quits
    while True:
        # Get text input from the user
        user_text = input("Enter text (or 'q' to quit): ").strip()
        # Check if user wants to quit
        if user_text.lower() == "q":
            print("Goodbye!")
            break

        # Translate and display results
        translated = translate_text(user_text, target_lang)
        print("\n--- Result ---")
        print("Original:", user_text)
        print("Translated:", translated)
        print("-------------\n")

        # Generate speech and play it
        # Only play audio if the translation is not empty
        if translated.strip():
            text_to_speech_and_play(translated, target_lang)
        else:
            print("Translation was empty; skipping playback.\n")


if __name__ == "__main__":
    main()
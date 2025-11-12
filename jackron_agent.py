"""
Jackron - Your Personal AI Assistant
A multilingual voice-controlled AI agent supporting English, Hindi, and Gujarati
"""

import os
import sys
import json
import time
import threading
import subprocess
from datetime import datetime
from typing import Dict, List, Optional

try:
    import speech_recognition as sr
    import pyttsx3
    import requests
    from googletrans import Translator
except ImportError:
    print("Installing required dependencies...")
    subprocess.check_call([sys.executable, "-m", "pip", "install",
                          "SpeechRecognition", "pyttsx3", "googletrans==4.0.0-rc1",
                          "requests", "pyaudio"])
    import speech_recognition as sr
    import pyttsx3
    import requests
    from googletrans import Translator


class JackronAgent:
    """
    Jackron - Your Personal AI Assistant
    Multilingual voice-controlled agent with system access
    """

    def __init__(self):
        self.name = "Jackron"
        self.recognizer = sr.Recognizer()
        self.translator = Translator()
        self.engine = pyttsx3.init()

        # Supported languages
        self.languages = {
            'english': 'en-US',
            'hindi': 'hi-IN',
            'gujarati': 'gu-IN'
        }

        # Current language (default: English)
        self.current_language = 'english'

        # Configure voice
        self.setup_voice()

        # Command history
        self.command_history = []

        # Wake word
        self.wake_word = "jackron"

        # Active status
        self.is_active = True
        self.listening = True

        print(f"\n{'='*60}")
        print(f"🤖 {self.name} AI Agent Initialized")
        print(f"{'='*60}")
        print(f"Languages: English, Hindi (हिंदी), Gujarati (ગુજરાતી)")
        print(f"Wake word: '{self.wake_word}'")
        print(f"{'='*60}\n")

    def setup_voice(self):
        """Configure text-to-speech engine"""
        voices = self.engine.getProperty('voices')
        self.engine.setProperty('rate', 175)  # Speed
        self.engine.setProperty('volume', 0.9)  # Volume

        # Try to set a better voice if available
        if len(voices) > 1:
            self.engine.setProperty('voice', voices[1].id)

    def speak(self, text: str, language: str = None):
        """
        Convert text to speech
        Args:
            text: Text to speak
            language: Target language (optional)
        """
        if language is None:
            language = self.current_language

        print(f"{self.name}: {text}")

        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print(f"Speech error: {e}")

    def listen(self) -> Optional[str]:
        """
        Listen for voice input
        Returns:
            Recognized text or None
        """
        try:
            with sr.Microphone() as source:
                print(f"\n🎤 Listening...")
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)

                # Try to recognize speech in current language
                lang_code = self.languages[self.current_language]
                text = self.recognizer.recognize_google(audio, language=lang_code)

                print(f"You said: {text}")
                return text.lower()

        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            print("Could not understand audio")
            return None
        except sr.RequestError as e:
            print(f"Recognition service error: {e}")
            return None
        except Exception as e:
            print(f"Error: {e}")
            return None

    def translate_text(self, text: str, target_lang: str) -> str:
        """
        Translate text to target language
        Args:
            text: Text to translate
            target_lang: Target language code (en, hi, gu)
        Returns:
            Translated text
        """
        try:
            lang_map = {'english': 'en', 'hindi': 'hi', 'gujarati': 'gu'}
            target = lang_map.get(target_lang, 'en')

            translation = self.translator.translate(text, dest=target)
            return translation.text
        except Exception as e:
            print(f"Translation error: {e}")
            return text

    def change_language(self, language: str):
        """Change the current operating language"""
        if language in self.languages:
            self.current_language = language
            response = f"Language changed to {language}"
            self.speak(response)
        else:
            self.speak("Language not supported")

    def get_system_info(self) -> Dict:
        """Get system information"""
        import platform

        info = {
            'system': platform.system(),
            'release': platform.release(),
            'version': platform.version(),
            'machine': platform.machine(),
            'processor': platform.processor(),
            'python_version': platform.python_version()
        }
        return info

    def execute_system_command(self, command: str) -> str:
        """
        Execute system commands safely
        Args:
            command: Command to execute
        Returns:
            Command output
        """
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30
            )
            return result.stdout if result.stdout else result.stderr
        except subprocess.TimeoutExpired:
            return "Command timeout"
        except Exception as e:
            return f"Error: {str(e)}"

    def list_files(self, directory: str = ".") -> List[str]:
        """List files in a directory"""
        try:
            files = os.listdir(directory)
            return files
        except Exception as e:
            return [f"Error: {str(e)}"]

    def read_file(self, filepath: str) -> str:
        """Read file contents"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            return content[:1000]  # Limit to first 1000 chars
        except Exception as e:
            return f"Error reading file: {str(e)}"

    def write_file(self, filepath: str, content: str):
        """Write content to file"""
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            return f"File written: {filepath}"
        except Exception as e:
            return f"Error writing file: {str(e)}"

    def search_web(self, query: str) -> str:
        """
        Search for information (simulated)
        In production, this would connect to search APIs
        """
        response = f"Searching for: {query}"
        return response

    def get_time(self) -> str:
        """Get current time"""
        now = datetime.now()
        time_str = now.strftime("%I:%M %p")
        return f"Current time is {time_str}"

    def get_date(self) -> str:
        """Get current date"""
        now = datetime.now()
        date_str = now.strftime("%A, %B %d, %Y")
        return f"Today is {date_str}"

    def process_command(self, command: str):
        """
        Process voice commands
        Args:
            command: Voice command text
        """
        command = command.lower().strip()

        # Store command in history
        self.command_history.append({
            'timestamp': datetime.now().isoformat(),
            'command': command,
            'language': self.current_language
        })

        # Language switching commands
        if 'switch to english' in command or 'english language' in command:
            self.change_language('english')

        elif 'switch to hindi' in command or 'hindi language' in command:
            self.change_language('hindi')

        elif 'switch to gujarati' in command or 'gujarati language' in command:
            self.change_language('gujarati')

        # Time and date
        elif 'time' in command or 'समय' in command or 'સમય' in command:
            response = self.get_time()
            self.speak(response)

        elif 'date' in command or 'तारीख' in command or 'તારીખ' in command:
            response = self.get_date()
            self.speak(response)

        # System information
        elif 'system info' in command or 'system information' in command:
            info = self.get_system_info()
            response = f"System: {info['system']}, Version: {info['release']}"
            self.speak(response)

        # File operations
        elif 'list files' in command or 'show files' in command:
            files = self.list_files()
            response = f"Found {len(files)} files: {', '.join(files[:5])}"
            self.speak(response)

        elif 'read file' in command:
            # Extract filename from command
            parts = command.split('read file')
            if len(parts) > 1:
                filename = parts[1].strip()
                content = self.read_file(filename)
                self.speak(f"File content: {content[:200]}")
            else:
                self.speak("Please specify a filename")

        # Web search
        elif 'search for' in command or 'search' in command:
            query = command.replace('search for', '').replace('search', '').strip()
            response = self.search_web(query)
            self.speak(response)

        # System commands
        elif 'open' in command:
            app = command.replace('open', '').strip()
            self.speak(f"Opening {app}")
            # In production, implement actual app launching

        # Information requests
        elif 'who are you' in command or 'what is your name' in command:
            self.speak(f"I am {self.name}, your personal AI assistant. I can help you with various tasks using voice commands in English, Hindi, and Gujarati.")

        elif 'what can you do' in command or 'help' in command:
            self.speak("I can tell you the time and date, search for information, manage files, execute system commands, and much more. Just ask me anything!")

        # Exit commands
        elif 'exit' in command or 'quit' in command or 'goodbye' in command or 'bye' in command:
            self.speak("Goodbye! Shutting down Jackron.")
            self.is_active = False

        # Sleep mode
        elif 'sleep' in command or 'stop listening' in command:
            self.speak("Going to sleep mode. Say my name to wake me up.")
            self.listening = False

        else:
            self.speak("I'm not sure how to help with that. Can you rephrase?")

    def run(self):
        """Main execution loop"""
        self.speak(f"Hello! I am {self.name}, your AI assistant. How can I help you today?")

        while self.is_active:
            try:
                # Listen for input
                command = self.listen()

                if command:
                    # Check for wake word if in sleep mode
                    if not self.listening:
                        if self.wake_word in command:
                            self.listening = True
                            self.speak("I'm awake! How can I help?")
                        continue

                    # Process command
                    self.process_command(command)

                time.sleep(0.5)

            except KeyboardInterrupt:
                self.speak("Interrupted. Shutting down.")
                break
            except Exception as e:
                print(f"Error in main loop: {e}")
                continue

        print(f"\n{self.name} has been shut down.")


def main():
    """Main entry point"""
    print("\n" + "="*60)
    print("  JACKRON - Your Personal AI Assistant")
    print("  Multilingual Voice-Controlled Agent")
    print("="*60 + "\n")

    try:
        agent = JackronAgent()
        agent.run()
    except KeyboardInterrupt:
        print("\nShutting down Jackron...")
    except Exception as e:
        print(f"Fatal error: {e}")


if __name__ == "__main__":
    main()

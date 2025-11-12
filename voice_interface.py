"""
Voice Interface for Jackron AI Agent
Handles speech recognition and text-to-speech
"""
import logging
import speech_recognition as sr
import pyttsx3
import threading
from typing import Optional, Callable
from config import config
from language_handler import language_handler

logger = logging.getLogger(__name__)

class VoiceInterface:
    """Handles voice input and output for the AI agent"""
    
    def __init__(self):
        # Initialize speech recognizer
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = config.ENERGY_THRESHOLD
        self.recognizer.dynamic_energy_threshold = True
        
        # Initialize text-to-speech engine
        self.tts_engine = pyttsx3.init()
        self.tts_engine.setProperty('rate', config.VOICE_RATE)
        self.tts_engine.setProperty('volume', config.VOICE_VOLUME)
        
        # Set up voices for different languages
        self._setup_voices()
        
        # Microphone
        self.microphone = None
        
        # Listening state
        self.is_listening = False
        self.listen_thread = None
        
        logger.info("Voice interface initialized")
    
    def _setup_voices(self):
        """Setup voices for different languages"""
        try:
            voices = self.tts_engine.getProperty('voices')
            
            # Try to find voices for each language
            for voice in voices:
                voice_name = voice.name.lower()
                voice_lang = voice.languages[0] if voice.languages else ''
                
                # English voice
                if 'english' in voice_name or 'en' in voice_lang:
                    if config.VOICE_IDS['en'] is None:
                        config.VOICE_IDS['en'] = voice.id
                
                # Hindi voice
                if 'hindi' in voice_name or 'hi' in voice_lang:
                    config.VOICE_IDS['hi'] = voice.id
                
                # Gujarati voice
                if 'gujarati' in voice_name or 'gu' in voice_lang:
                    config.VOICE_IDS['gu'] = voice.id
            
            # Default to first voice if no specific language voice found
            if config.VOICE_IDS['en'] is None and voices:
                config.VOICE_IDS['en'] = voices[0].id
            
            logger.info(f"Available voices configured: {config.VOICE_IDS}")
            
        except Exception as e:
            logger.error(f"Error setting up voices: {e}")
    
    def speak(self, text: str, lang_code: Optional[str] = None):
        """
        Convert text to speech
        
        Args:
            text: Text to speak
            lang_code: Language code for the voice
        """
        try:
            lang = lang_code or language_handler.get_current_language()
            
            # Set voice for the language
            voice_id = config.VOICE_IDS.get(lang, config.VOICE_IDS['en'])
            if voice_id:
                self.tts_engine.setProperty('voice', voice_id)
            
            logger.info(f"Speaking ({lang}): {text}")
            self.tts_engine.say(text)
            self.tts_engine.runAndWait()
            
        except Exception as e:
            logger.error(f"Error in text-to-speech: {e}")
    
    def listen(self, timeout: Optional[int] = None, phrase_time_limit: Optional[int] = None) -> Optional[str]:
        """
        Listen for voice input and convert to text
        
        Args:
            timeout: Seconds to wait for speech to start
            phrase_time_limit: Maximum seconds for a phrase
            
        Returns:
            Recognized text or None if recognition failed
        """
        try:
            with sr.Microphone() as source:
                logger.info("Listening...")
                
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                
                # Listen for audio
                audio = self.recognizer.listen(
                    source,
                    timeout=timeout or config.RECOGNITION_TIMEOUT,
                    phrase_time_limit=phrase_time_limit or config.RECOGNITION_PHRASE_LIMIT
                )
                
                logger.info("Processing speech...")
                
                # Try to recognize speech in multiple languages
                text = self._recognize_multilingual(audio)
                
                if text:
                    logger.info(f"Recognized: {text}")
                    return text
                else:
                    logger.warning("Could not recognize speech")
                    return None
                    
        except sr.WaitTimeoutError:
            logger.warning("Listening timed out")
            return None
        except sr.UnknownValueError:
            logger.warning("Could not understand audio")
            return None
        except Exception as e:
            logger.error(f"Error in speech recognition: {e}")
            return None
    
    def _recognize_multilingual(self, audio) -> Optional[str]:
        """
        Try to recognize speech in multiple languages
        
        Args:
            audio: Audio data from microphone
            
        Returns:
            Recognized text or None
        """
        # Try current language first
        current_lang = language_handler.get_current_language()
        
        # Language codes for Google Speech Recognition
        lang_codes = {
            'en': 'en-US',
            'hi': 'hi-IN',
            'gu': 'gu-IN'
        }
        
        # Try current language
        try:
            text = self.recognizer.recognize_google(
                audio, 
                language=lang_codes.get(current_lang, 'en-US')
            )
            return text
        except sr.UnknownValueError:
            pass
        except sr.RequestError as e:
            logger.error(f"Recognition service error: {e}")
        
        # Try other languages
        for lang_code in ['en', 'hi', 'gu']:
            if lang_code == current_lang:
                continue
            
            try:
                text = self.recognizer.recognize_google(
                    audio,
                    language=lang_codes.get(lang_code, 'en-US')
                )
                # Update current language if recognized in different language
                language_handler.set_current_language(lang_code)
                return text
            except (sr.UnknownValueError, sr.RequestError):
                continue
        
        return None
    
    def listen_for_wake_word(self, callback: Optional[Callable] = None) -> bool:
        """
        Listen for the wake word to activate the agent
        
        Args:
            callback: Function to call when wake word is detected
            
        Returns:
            True if wake word detected, False otherwise
        """
        try:
            text = self.listen(timeout=10)
            
            if text and config.WAKE_WORD.lower() in text.lower():
                logger.info("Wake word detected!")
                if callback:
                    callback()
                return True
            
            return False
            
        except Exception as e:
            logger.error(f"Error listening for wake word: {e}")
            return False
    
    def start_continuous_listening(self, command_callback: Callable):
        """
        Start continuous listening mode in a separate thread
        
        Args:
            command_callback: Function to call with recognized commands
        """
        if self.is_listening:
            logger.warning("Already listening")
            return
        
        self.is_listening = True
        
        def listen_loop():
            logger.info("Starting continuous listening mode")
            
            while self.is_listening:
                try:
                    # Listen for wake word
                    if self.listen_for_wake_word():
                        self.speak("Yes, I'm listening")
                        
                        # Listen for command
                        command = self.listen(timeout=10)
                        
                        if command:
                            # Process command through callback
                            command_callback(command)
                        else:
                            self.speak("I didn't catch that")
                            
                except KeyboardInterrupt:
                    break
                except Exception as e:
                    logger.error(f"Error in listening loop: {e}")
            
            logger.info("Stopped continuous listening")
        
        self.listen_thread = threading.Thread(target=listen_loop, daemon=True)
        self.listen_thread.start()
    
    def stop_continuous_listening(self):
        """Stop continuous listening mode"""
        self.is_listening = False
        if self.listen_thread:
            self.listen_thread.join(timeout=2)
        logger.info("Continuous listening stopped")
    
    def test_microphone(self) -> bool:
        """
        Test if microphone is working
        
        Returns:
            True if microphone is working, False otherwise
        """
        try:
            with sr.Microphone() as source:
                logger.info("Testing microphone...")
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                logger.info("Microphone is working")
                return True
        except Exception as e:
            logger.error(f"Microphone test failed: {e}")
            return False
    
    def list_microphones(self):
        """List available microphones"""
        try:
            mics = sr.Microphone.list_microphone_names()
            logger.info("Available microphones:")
            for i, mic in enumerate(mics):
                logger.info(f"  {i}: {mic}")
            return mics
        except Exception as e:
            logger.error(f"Error listing microphones: {e}")
            return []
    
    def set_microphone(self, device_index: int):
        """
        Set the microphone to use
        
        Args:
            device_index: Index of the microphone device
        """
        try:
            self.microphone = sr.Microphone(device_index=device_index)
            logger.info(f"Microphone set to device {device_index}")
        except Exception as e:
            logger.error(f"Error setting microphone: {e}")

# Create a global voice interface instance
voice_interface = VoiceInterface()

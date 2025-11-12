"""
Language Handler for Jackron AI Agent
Handles multilingual support for English, Hindi, and Gujarati
"""
import logging
from typing import Optional, Dict
from langdetect import detect, LangDetectException
from googletrans import Translator
from config import config

logger = logging.getLogger(__name__)

class LanguageHandler:
    """Handles language detection, translation, and multilingual responses"""
    
    def __init__(self):
        self.translator = Translator()
        self.current_language = config.DEFAULT_LANGUAGE
        self.supported_languages = config.SUPPORTED_LANGUAGES
        
    def detect_language(self, text: str) -> str:
        """
        Detect the language of the input text
        
        Args:
            text: Input text to detect language
            
        Returns:
            Language code (en, hi, gu)
        """
        try:
            detected = detect(text)
            
            # Map detected language to supported languages
            if detected in self.supported_languages:
                return detected
            
            # Default to English if unsupported language
            logger.warning(f"Unsupported language detected: {detected}, defaulting to English")
            return 'en'
            
        except LangDetectException as e:
            logger.error(f"Language detection error: {e}")
            return self.current_language
    
    def translate_text(self, text: str, target_lang: str, source_lang: str = 'auto') -> str:
        """
        Translate text from source language to target language
        
        Args:
            text: Text to translate
            target_lang: Target language code
            source_lang: Source language code (auto-detect if 'auto')
            
        Returns:
            Translated text
        """
        try:
            if source_lang == target_lang:
                return text
            
            translation = self.translator.translate(
                text, 
                src=source_lang, 
                dest=target_lang
            )
            return translation.text
            
        except Exception as e:
            logger.error(f"Translation error: {e}")
            return text
    
    def translate_to_english(self, text: str) -> str:
        """
        Translate any text to English for processing
        
        Args:
            text: Input text in any supported language
            
        Returns:
            English translation
        """
        detected_lang = self.detect_language(text)
        
        if detected_lang == 'en':
            return text
        
        return self.translate_text(text, 'en', detected_lang)
    
    def translate_from_english(self, text: str, target_lang: str) -> str:
        """
        Translate English text to target language
        
        Args:
            text: English text
            target_lang: Target language code
            
        Returns:
            Translated text
        """
        if target_lang == 'en':
            return text
        
        return self.translate_text(text, target_lang, 'en')
    
    def get_response_in_language(self, english_response: str, target_lang: str) -> str:
        """
        Get response in the target language
        
        Args:
            english_response: Response in English
            target_lang: Target language for response
            
        Returns:
            Response in target language
        """
        return self.translate_from_english(english_response, target_lang)
    
    def process_multilingual_input(self, text: str) -> Dict[str, str]:
        """
        Process multilingual input and return both original and English version
        
        Args:
            text: Input text in any language
            
        Returns:
            Dictionary with original text, detected language, and English translation
        """
        detected_lang = self.detect_language(text)
        english_text = self.translate_to_english(text)
        
        return {
            'original': text,
            'language': detected_lang,
            'english': english_text,
            'language_name': self.supported_languages.get(detected_lang, 'Unknown')
        }
    
    def set_current_language(self, lang_code: str) -> bool:
        """
        Set the current language for responses
        
        Args:
            lang_code: Language code to set
            
        Returns:
            True if successful, False otherwise
        """
        if lang_code in self.supported_languages:
            self.current_language = lang_code
            logger.info(f"Language set to: {self.supported_languages[lang_code]}")
            return True
        else:
            logger.warning(f"Unsupported language code: {lang_code}")
            return False
    
    def get_current_language(self) -> str:
        """Get the current language code"""
        return self.current_language
    
    def get_greeting(self, lang_code: Optional[str] = None) -> str:
        """
        Get a greeting message in the specified language
        
        Args:
            lang_code: Language code (uses current language if None)
            
        Returns:
            Greeting message
        """
        lang = lang_code or self.current_language
        greetings = config.GREETINGS.get(lang, config.GREETINGS['en'])
        
        import random
        return random.choice(greetings)
    
    def get_error_message(self, error_key: str, lang_code: Optional[str] = None) -> str:
        """
        Get an error message in the specified language
        
        Args:
            error_key: Key for the error message
            lang_code: Language code (uses current language if None)
            
        Returns:
            Error message
        """
        lang = lang_code or self.current_language
        errors = config.ERROR_MESSAGES.get(lang, config.ERROR_MESSAGES['en'])
        
        return errors.get(error_key, "An error occurred.")
    
    def is_language_switch_command(self, text: str) -> Optional[str]:
        """
        Check if the text is a language switch command
        
        Args:
            text: Input text
            
        Returns:
            Language code if it's a switch command, None otherwise
        """
        text_lower = text.lower()
        
        # English commands
        if 'switch to english' in text_lower or 'speak english' in text_lower:
            return 'en'
        elif 'switch to hindi' in text_lower or 'speak hindi' in text_lower:
            return 'hi'
        elif 'switch to gujarati' in text_lower or 'speak gujarati' in text_lower:
            return 'gu'
        
        # Hindi commands
        elif 'अंग्रेजी में बोलो' in text_lower or 'english' in text_lower:
            return 'en'
        elif 'हिंदी में बोलो' in text_lower or 'hindi' in text_lower:
            return 'hi'
        elif 'गुजराती में बोलो' in text_lower or 'gujarati' in text_lower:
            return 'gu'
        
        # Gujarati commands
        elif 'અંગ્રેજીમાં બોલો' in text_lower:
            return 'en'
        elif 'હિન્દીમાં બોલો' in text_lower:
            return 'hi'
        elif 'ગુજરાતીમાં બોલો' in text_lower:
            return 'gu'
        
        return None
    
    def format_response(self, response: str, lang_code: Optional[str] = None) -> str:
        """
        Format and translate response to the target language
        
        Args:
            response: Response text in English
            lang_code: Target language code
            
        Returns:
            Formatted response in target language
        """
        lang = lang_code or self.current_language
        
        if lang == 'en':
            return response
        
        return self.translate_from_english(response, lang)

# Create a global language handler instance
language_handler = LanguageHandler()

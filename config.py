"""
Jackron AI Agent Configuration
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Configuration class for Jackron AI Agent"""
    
    # Agent Identity
    AGENT_NAME = "Jackron"
    WAKE_WORD = "hey jackron"
    
    # API Keys (Set these in .env file or environment variables)
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    
    # Language Settings
    SUPPORTED_LANGUAGES = {
        'en': 'English',
        'hi': 'Hindi',
        'gu': 'Gujarati'
    }
    DEFAULT_LANGUAGE = 'en'
    
    # Voice Settings
    VOICE_RATE = 150  # Speech rate (words per minute)
    VOICE_VOLUME = 0.9  # Volume (0.0 to 1.0)
    
    # Voice IDs for different languages (pyttsx3)
    VOICE_IDS = {
        'en': None,  # Will use default English voice
        'hi': None,  # Will use Hindi voice if available
        'gu': None   # Will use Gujarati voice if available
    }
    
    # Speech Recognition Settings
    RECOGNITION_TIMEOUT = 5  # Seconds to wait for speech
    RECOGNITION_PHRASE_LIMIT = 10  # Maximum seconds for a phrase
    ENERGY_THRESHOLD = 4000  # Microphone sensitivity
    
    # AI Model Settings
    USE_OPENAI = True  # Set to False to use local models only
    OPENAI_MODEL = "gpt-3.5-turbo"
    MAX_TOKENS = 500
    TEMPERATURE = 0.7
    
    # Device Control Settings
    ALLOW_FILE_OPERATIONS = True
    ALLOW_APP_CONTROL = True
    ALLOW_SYSTEM_COMMANDS = True
    SAFE_MODE = False  # If True, asks for confirmation before dangerous operations
    
    # Paths
    BASE_DIR = Path(__file__).parent
    LOGS_DIR = BASE_DIR / "logs"
    DATA_DIR = BASE_DIR / "data"
    
    # Create directories if they don't exist
    LOGS_DIR.mkdir(exist_ok=True)
    DATA_DIR.mkdir(exist_ok=True)
    
    # Logging
    LOG_LEVEL = "INFO"
    LOG_FILE = LOGS_DIR / "jackron.log"
    
    # Command Categories
    COMMAND_CATEGORIES = {
        'file': ['open', 'create', 'delete', 'move', 'copy', 'read', 'write'],
        'app': ['launch', 'open', 'close', 'kill', 'start', 'stop'],
        'system': ['shutdown', 'restart', 'sleep', 'lock', 'volume', 'brightness'],
        'web': ['search', 'browse', 'google', 'youtube', 'wikipedia'],
        'info': ['weather', 'news', 'time', 'date', 'calendar'],
        'general': ['help', 'exit', 'quit', 'stop', 'pause', 'resume']
    }
    
    # System Prompts for AI
    SYSTEM_PROMPT = f"""You are {AGENT_NAME}, an advanced AI assistant similar to JARVIS from Iron Man. 
You are helpful, intelligent, and capable of controlling the user's device. 
You can understand and respond in English, Hindi, and Gujarati.
You have access to file operations, application control, web browsing, and system information.
Be concise, professional, and proactive in helping the user.
When executing commands, explain what you're doing briefly."""

    # Greeting Messages
    GREETINGS = {
        'en': [
            f"Hello! {AGENT_NAME} at your service.",
            f"Good to see you! {AGENT_NAME} is ready.",
            f"{AGENT_NAME} online and ready to assist."
        ],
        'hi': [
            f"नमस्ते! {AGENT_NAME} आपकी सेवा में।",
            f"आपको देखकर अच्छा लगा! {AGENT_NAME} तैयार है।",
            f"{AGENT_NAME} ऑनलाइन है और मदद के लिए तैयार है।"
        ],
        'gu': [
            f"નમસ્તે! {AGENT_NAME} તમારી સેવામાં.",
            f"તમને જોઈને સારું લાગ્યું! {AGENT_NAME} તૈયાર છે.",
            f"{AGENT_NAME} ઓનલાઇન છે અને મદદ માટે તૈયાર છે."
        ]
    }
    
    # Error Messages
    ERROR_MESSAGES = {
        'en': {
            'no_api_key': "OpenAI API key not found. Please set OPENAI_API_KEY in .env file.",
            'recognition_error': "Sorry, I couldn't understand that. Please try again.",
            'command_failed': "I encountered an error executing that command.",
            'permission_denied': "I don't have permission to perform that action."
        },
        'hi': {
            'no_api_key': "OpenAI API कुंजी नहीं मिली। कृपया .env फ़ाइल में OPENAI_API_KEY सेट करें।",
            'recognition_error': "क्षमा करें, मैं समझ नहीं पाया। कृपया पुनः प्रयास करें।",
            'command_failed': "उस कमांड को निष्पादित करने में त्रुटि हुई।",
            'permission_denied': "मुझे वह कार्य करने की अनुमति नहीं है।"
        },
        'gu': {
            'no_api_key': "OpenAI API કી મળી નથી. કૃપા કરીને .env ફાઇલમાં OPENAI_API_KEY સેટ કરો.",
            'recognition_error': "માફ કરશો, હું સમજી શક્યો નહીં. કૃપા કરીને ફરી પ્રયાસ કરો.",
            'command_failed': "તે આદેશ ચલાવવામાં ભૂલ આવી.",
            'permission_denied': "મને તે ક્રિયા કરવાની પરવાનગી નથી."
        }
    }

# Create a global config instance
config = Config()

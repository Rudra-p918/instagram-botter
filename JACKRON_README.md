# Jackron AI Agent 🤖

An advanced voice-controlled AI assistant inspired by JARVIS from Iron Man, with full device access and multilingual support.

## Features ✨

### 🎤 Voice Control
- Wake word activation: "Hey Jackron"
- Continuous listening mode
- Speech recognition in English, Hindi, and Gujarati
- Natural text-to-speech responses

### 🌍 Multilingual Support
- **English** - Full support
- **Hindi (हिंदी)** - Full support  
- **Gujarati (ગુજરાતી)** - Full support
- Automatic language detection
- Real-time translation

### 💻 Device Control
- **File Operations**: Create, read, delete, search files
- **Application Control**: Open/close applications
- **System Information**: CPU, memory, disk, battery status
- **Screen Control**: Take screenshots
- **Volume Control**: Adjust system volume
- **Web Operations**: Search web, open URLs

### 🧠 AI Intelligence
- OpenAI GPT integration for natural conversations
- Context-aware responses
- Command understanding in multiple languages
- Fallback responses when offline

## Installation 🚀

### Prerequisites
- Python 3.8 or higher
- Microphone (for voice mode)
- Speakers (for audio output)

### Step 1: Install Dependencies

```bash
# Install pip if not already installed
python3 -m ensurepip --upgrade

# Install required packages
pip install -r requirements.txt
```

### Step 2: Install System Dependencies

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install -y portaudio19-dev python3-pyaudio espeak ffmpeg
```

#### macOS
```bash
brew install portaudio
```

#### Windows
- PyAudio wheels are included in requirements.txt
- Install espeak from: http://espeak.sourceforge.net/

### Step 3: Configure API Keys

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=your_actual_api_key_here
```

Get your OpenAI API key from: https://platform.openai.com/api-keys

## Usage 🎯

### Quick Start

```bash
# Run the agent
python3 run_jackron.py
```

Or directly:
```bash
python3 jackron_core.py
```

### Modes

**1. Voice Mode** (Recommended)
- Uses microphone for input
- Speaks responses
- Wake word activation

**2. Text Mode**
- Keyboard input
- Text output
- No microphone required

### Example Commands

#### File Operations
```
"Hey Jackron, create file named test.txt"
"Hey Jackron, read file named test.txt"
"Hey Jackron, list files"
"Hey Jackron, delete file named test.txt"
```

#### Application Control
```
"Hey Jackron, open chrome"
"Hey Jackron, open calculator"
"Hey Jackron, close firefox"
"Hey Jackron, show running apps"
```

#### System Information
```
"Hey Jackron, system info"
"Hey Jackron, battery status"
"Hey Jackron, what time is it"
"Hey Jackron, what's the date"
```

#### Web Operations
```
"Hey Jackron, search for Python tutorials"
"Hey Jackron, google artificial intelligence"
"Hey Jackron, open website github.com"
```

#### Other Commands
```
"Hey Jackron, take screenshot"
"Hey Jackron, set volume to 50"
"Hey Jackron, help"
"Hey Jackron, exit"
```

#### Language Switching
```
"Hey Jackron, switch to Hindi"
"Hey Jackron, हिंदी में बोलो"
"Hey Jackron, switch to Gujarati"
"Hey Jackron, ગુજરાતીમાં બોલો"
```

### Hindi Commands (हिंदी आदेश)
```
"हे जैक्रोन, फाइल बनाओ"
"हे जैक्रोन, क्रोम खोलो"
"हे जैक्रोन, सिस्टम जानकारी"
"हे जैक्रोन, समय क्या है"
```

### Gujarati Commands (ગુજરાતી આદેશો)
```
"હે જેક્રોન, ફાઇલ બનાવો"
"હે જેક્રોન, ક્રોમ ખોલો"
"હે જેક્રોન, સિસ્ટમ માહિતી"
"હે જેક્રોન, સમય શું છે"
```

## Configuration ⚙️

Edit `config.py` to customize:

- **Wake word**: Change activation phrase
- **Voice settings**: Rate, volume, language voices
- **Recognition settings**: Timeout, sensitivity
- **AI settings**: Model, temperature, max tokens
- **Security**: Enable/disable file operations, app control
- **Safe mode**: Require confirmation for dangerous operations

## Architecture 🏗️

```
jackron_core.py          # Main agent logic and command processing
├── voice_interface.py   # Speech recognition and text-to-speech
├── language_handler.py  # Multilingual support and translation
├── device_controller.py # System operations and device access
└── config.py           # Configuration and settings
```

## Troubleshooting 🔧

### Microphone Not Working
```bash
# Test microphone
python3 -c "from voice_interface import voice_interface; voice_interface.test_microphone()"

# List available microphones
python3 -c "from voice_interface import voice_interface; voice_interface.list_microphones()"
```

### PyAudio Installation Issues

**Linux:**
```bash
sudo apt-get install portaudio19-dev
pip install pyaudio
```

**macOS:**
```bash
brew install portaudio
pip install pyaudio
```

**Windows:**
```bash
pip install pipwin
pipwin install pyaudio
```

### OpenAI API Errors
- Check your API key in `.env`
- Verify you have credits: https://platform.openai.com/account/usage
- Agent will work with limited functionality without API key

### Language Recognition Issues
- Speak clearly and at normal pace
- Reduce background noise
- Adjust microphone sensitivity in `config.py`

## Security & Permissions 🔒

Jackron has access to:
- File system (read/write/delete)
- Running applications
- System commands
- Network access

**Safety Features:**
- Safe mode for dangerous operations
- Configurable permissions
- Command logging
- No automatic execution of system commands

**Recommendations:**
- Review `config.py` security settings
- Enable safe mode for production use
- Monitor logs in `logs/jackron.log`
- Don't share your `.env` file

## Advanced Usage 🚀

### Custom Commands

Add custom commands in `jackron_core.py`:

```python
def _execute_command(self, command: str) -> Optional[str]:
    # Add your custom command
    if 'my custom command' in command.lower():
        return self._handle_my_custom_command(command)
    # ... rest of code
```

### API Integration

Add weather, news, or other APIs:

```python
def _handle_weather(self, command: str) -> str:
    # Integrate weather API
    api_key = os.getenv('WEATHER_API_KEY')
    # ... implementation
```

### Background Mode

Run as a background service:

```bash
# Linux/macOS
nohup python3 jackron_core.py &

# Windows
pythonw jackron_core.py
```

## Contributing 🤝

Contributions are welcome! Areas for improvement:
- Additional language support
- More device control features
- Smart home integration
- Calendar and reminder system
- Email integration
- Better AI context management

## License 📄

This project is open source and available for personal and educational use.

## Credits 👏

Inspired by JARVIS from Marvel's Iron Man universe.

Built with:
- OpenAI GPT for AI intelligence
- Google Speech Recognition for voice input
- pyttsx3 for text-to-speech
- psutil for system control

## Support 💬

For issues, questions, or suggestions:
1. Check the troubleshooting section
2. Review logs in `logs/jackron.log`
3. Test individual components

---

**Jackron AI Agent** - Your personal AI assistant with full device control 🚀

# 🤖 Jackron - Your Personal AI Assistant

A powerful multilingual voice-controlled AI agent inspired by JARVIS from Iron Man. Jackron can understand and respond in **English, Hindi (हिंदी), and Gujarati (ગુજરાતી)** with full system access capabilities.

## ✨ Features

### 🌍 Multilingual Support
- **English** - Full voice recognition and response
- **Hindi (हिंदी)** - Native speech understanding
- **Gujarati (ગુજરાતી)** - Complete language support
- Real-time language switching

### 🎤 Voice Control
- Wake word activation: "Jackron"
- Natural language processing
- Continuous listening mode
- Sleep/wake functionality

### 💻 System Access & Control
- **File Management**
  - List files and directories
  - Read file contents
  - Write/create files
  - Navigate file system

- **System Information**
  - Get system details
  - Check date and time
  - Monitor system resources

- **Command Execution**
  - Execute system commands
  - Open applications
  - Control system processes

### 🧠 AI Capabilities
- Natural language understanding
- Context-aware responses
- Command history tracking
- Multi-language translation
- Information search

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- Microphone for voice input
- Speakers/headphones for audio output

### Quick Setup

1. **Clone or download the project**
   ```bash
   cd /path/to/jackron
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

   For Linux users (Amazon Linux/Ubuntu):
   ```bash
   # Install PortAudio (required for PyAudio)
   sudo dnf install portaudio-devel  # Amazon Linux
   # OR
   sudo apt-get install portaudio19-dev  # Ubuntu/Debian

   pip install -r requirements.txt
   ```

3. **Run Jackron**
   ```bash
   python jackron_agent.py
   ```

## 📖 Usage Guide

### Starting Jackron

```bash
python jackron_agent.py
```

You'll see:
```
============================================================
🤖 Jackron AI Agent Initialized
============================================================
Languages: English, Hindi (हिंदी), Gujarati (ગુજરાતી)
Wake word: 'jackron'
============================================================

Jackron: Hello! I am Jackron, your AI assistant. How can I help you today?
🎤 Listening...
```

### Voice Commands

#### Language Control
- "Switch to English"
- "Switch to Hindi" / "Hindi language"
- "Switch to Gujarati" / "Gujarati language"

#### Time & Date
- "What time is it?" / "Tell me the time"
- "What's the date?" / "Today's date"
- "समय बताओ" (Hindi)
- "સમય શું છે?" (Gujarati)

#### File Operations
- "List files" - Show files in current directory
- "Read file [filename]" - Read specific file
- "Show files" - Display file listing

#### System Information
- "System info" - Get system details
- "System information"

#### Search & Information
- "Search for [query]"
- "Tell me about [topic]"
- "Search [anything]"

#### Application Control
- "Open [application name]"
- "Launch [app]"

#### Agent Information
- "Who are you?"
- "What is your name?"
- "What can you do?"
- "Help"

#### Power Management
- "Sleep" - Put Jackron in sleep mode
- "Stop listening" - Pause listening
- Say "Jackron" to wake up
- "Exit" / "Quit" / "Goodbye" / "Bye" - Shut down

### Example Conversation

```
You: Jackron, what time is it?
Jackron: Current time is 02:30 PM

You: List files
Jackron: Found 8 files: jackron_agent.py, requirements.txt, README.md...

You: Switch to Hindi
Jackron: Language changed to hindi

You: समय बताओ
Jackron: Current time is 02:31 PM

You: Switch to English
Jackron: Language changed to english

You: What can you do?
Jackron: I can tell you the time and date, search for information,
         manage files, execute system commands, and much more. Just ask me anything!

You: Goodbye
Jackron: Goodbye! Shutting down Jackron.
```

## 🛠️ Advanced Configuration

### Customizing Voice Settings

Edit `jackron_agent.py` in the `setup_voice()` method:

```python
def setup_voice(self):
    voices = self.engine.getProperty('voices')
    self.engine.setProperty('rate', 175)  # Speech speed (100-200)
    self.engine.setProperty('volume', 0.9)  # Volume (0.0-1.0)
```

### Adding Custom Commands

Add new commands in the `process_command()` method:

```python
elif 'your command' in command:
    # Your custom logic here
    self.speak("Your response")
```

### Changing Wake Word

Modify the wake word in `__init__()`:

```python
self.wake_word = "jackron"  # Change to your preferred wake word
```

## 🔧 System Requirements

### Minimum Requirements
- **OS**: Windows 10/11, macOS 10.14+, Linux (Ubuntu 18.04+, Amazon Linux 2023)
- **RAM**: 4GB
- **Storage**: 500MB free space
- **Microphone**: Any working microphone
- **Internet**: Required for speech recognition

### Recommended
- **RAM**: 8GB or more
- **Microphone**: Noise-canceling microphone
- **Internet**: Stable broadband connection

## 🌐 Language Support Details

### English (en-US)
- Full voice recognition
- Native TTS (Text-to-Speech)
- All commands supported

### Hindi (हिंदी) (hi-IN)
- Google Speech Recognition
- Devanagari script support
- Translation powered by Google Translate

### Gujarati (ગુજરાતી) (gu-IN)
- Google Speech Recognition
- Gujarati script support
- Translation powered by Google Translate

## 🎯 Command Categories

| Category | Commands | Examples |
|----------|----------|----------|
| **Language** | Switch language | "Switch to Hindi" |
| **Time** | Get time/date | "What time is it?" |
| **Files** | File operations | "List files", "Read file" |
| **System** | System info | "System info" |
| **Search** | Web search | "Search for Python tutorials" |
| **Apps** | Launch apps | "Open Chrome" |
| **Power** | Sleep/Wake/Exit | "Sleep", "Exit" |

## 🐛 Troubleshooting

### Microphone Not Working
1. Check system permissions for microphone access
2. Test microphone with other applications
3. Verify PyAudio installation: `python -c "import pyaudio"`

### Speech Recognition Errors
- Ensure stable internet connection
- Speak clearly and closer to microphone
- Reduce background noise
- Check microphone sensitivity settings

### Import Errors
```bash
# Reinstall dependencies
pip uninstall -y SpeechRecognition pyttsx3 googletrans
pip install -r requirements.txt
```

### PyAudio Installation Issues

**Linux:**
```bash
sudo dnf install portaudio-devel python3-devel  # Amazon Linux/Fedora
# OR
sudo apt-get install portaudio19-dev python3-dev  # Ubuntu/Debian
pip install pyaudio
```

**Windows:**
```bash
pip install pipwin
pipwin install pyaudio
```

**macOS:**
```bash
brew install portaudio
pip install pyaudio
```

## 🔐 Security & Privacy

- Voice data is processed through Google Speech Recognition API
- Command history is stored locally only
- No data is transmitted to third-party servers (except speech recognition)
- File operations respect system permissions
- System commands execute with user privileges

## 🚀 Future Enhancements

- [ ] Integration with Claude AI for advanced reasoning
- [ ] Weather information
- [ ] Email management
- [ ] Calendar integration
- [ ] Smart home control
- [ ] News updates
- [ ] Music playback control
- [ ] Reminder/alarm functionality
- [ ] Screen capture and analysis
- [ ] Natural conversation memory
- [ ] More languages support

## 📝 Technical Architecture

```
Jackron Agent
├── Speech Recognition (Google API)
├── Text-to-Speech (pyttsx3)
├── Translation Engine (Google Translate)
├── Command Processor
├── System Interface
│   ├── File Operations
│   ├── System Commands
│   └── Application Control
└── Voice Interface
    ├── Wake Word Detection
    ├── Continuous Listening
    └── Response Generation
```

## 🤝 Contributing

Feel free to enhance Jackron with new features:

1. Add new command patterns in `process_command()`
2. Implement new system capabilities
3. Add more language support
4. Improve voice recognition accuracy
5. Enhance natural language understanding

## 📄 License

This project is open-source and available for personal and educational use.

## 👨‍💻 Developer Notes

### Key Components

1. **JackronAgent Class**: Main agent controller
2. **Speech Recognition**: Handles voice input
3. **TTS Engine**: Manages voice output
4. **Command Processor**: Parses and executes commands
5. **System Interface**: Provides system-level access

### Architecture Diagram

```
User Voice Input → Microphone → Speech Recognition
                                      ↓
                              Language Detection
                                      ↓
                              Command Processing
                                      ↓
                    ┌─────────────────┴─────────────────┐
                    ↓                 ↓                  ↓
              File System        System Info        Web Search
                    ↓                 ↓                  ↓
              Response Generation ←────┘
                    ↓
              Text-to-Speech → Speaker Output
```

## 🎓 Learning Resources

- **Speech Recognition**: [SpeechRecognition Docs](https://pypi.org/project/SpeechRecognition/)
- **Text-to-Speech**: [pyttsx3 Docs](https://pyttsx3.readthedocs.io/)
- **Google Translate**: [googletrans Docs](https://py-googletrans.readthedocs.io/)

## 💡 Tips for Best Experience

1. **Clear Audio**: Use in a quiet environment
2. **Good Microphone**: Invest in a quality mic
3. **Stable Internet**: Required for speech recognition
4. **Clear Commands**: Speak naturally but clearly
5. **Wake Word**: Always start with "Jackron" when in sleep mode

---

**Built with ❤️ for seamless voice interaction**

*"Your personal AI assistant that actually listens - in multiple languages!"*

---

## 📞 Support

For issues, questions, or feature requests:
- Check the Troubleshooting section
- Review example commands
- Verify system requirements
- Test with simple commands first

## 🌟 Quick Start Checklist

- [ ] Python 3.7+ installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Microphone connected and working
- [ ] Internet connection active
- [ ] Run `python jackron_agent.py`
- [ ] Say "Hello Jackron"
- [ ] Start commanding!

**Welcome to the future of voice-controlled AI assistance with Jackron!** 🚀

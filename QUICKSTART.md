# 🚀 Jackron Quick Start Guide

Get Jackron running in 3 simple steps!

## Step 1: Install Dependencies

### Option A: Automatic Installation (Recommended)
```bash
bash setup.sh
```

### Option B: Manual Installation
```bash
pip install -r requirements.txt
```

### Option C: Using Launcher
```bash
python3 launcher.py
# Will auto-install missing dependencies
```

## Step 2: Start Jackron

```bash
python3 jackron_agent.py
```

## Step 3: Start Talking!

Once you see:
```
🎤 Listening...
```

Try these commands:

### First Commands to Try

1. **Basic Greeting**
   - "Hello Jackron"
   - "What can you do?"

2. **Time & Date**
   - "What time is it?"
   - "What's today's date?"

3. **System Info**
   - "System info"
   - "List files"

4. **Language Switching**
   - "Switch to Hindi"
   - "Switch to Gujarati"
   - "Switch to English"

## Common Issues & Quick Fixes

### Issue: Microphone not detected
**Fix:** Check system permissions and microphone connection

### Issue: PyAudio installation fails
**Fix (Linux):**
```bash
sudo dnf install portaudio-devel  # Amazon Linux
# OR
sudo apt-get install portaudio19-dev  # Ubuntu
```

### Issue: Speech recognition not working
**Fix:** Check internet connection (required for Google Speech API)

## Voice Commands Cheat Sheet

| Command | What it does |
|---------|--------------|
| "What time is it?" | Gets current time |
| "What's the date?" | Gets today's date |
| "List files" | Shows files in directory |
| "System info" | Shows system information |
| "Switch to Hindi" | Changes to Hindi language |
| "Search for [topic]" | Searches for information |
| "Who are you?" | Introduces Jackron |
| "Help" | Lists available commands |
| "Sleep" | Puts Jackron in sleep mode |
| "Exit" | Shuts down Jackron |

## Testing Your Setup

Run this test command:
```bash
python3 -c "import speech_recognition, pyttsx3; print('✓ Ready to go!')"
```

If you see `✓ Ready to go!`, you're all set!

## Need More Help?

- Full documentation: `JACKRON_README.md`
- Configuration: Edit `config.json`
- Custom commands: Modify `jackron_agent.py`

---

**You're ready to experience the future with Jackron!** 🎉

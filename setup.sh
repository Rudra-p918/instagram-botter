#!/bin/bash

echo "================================================"
echo "  Jackron AI Agent - Installation Script"
echo "================================================"
echo ""

# Check Python version
echo "[1/5] Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed!"
    echo "Please install Python 3.7 or higher"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
echo "✓ Python $PYTHON_VERSION found"
echo ""

# Check pip
echo "[2/5] Checking pip installation..."
if ! command -v pip3 &> /dev/null; then
    echo "ERROR: pip3 is not installed!"
    echo "Installing pip..."
    python3 -m ensurepip --upgrade
fi
echo "✓ pip is ready"
echo ""

# Install system dependencies (Linux)
echo "[3/5] Installing system dependencies..."
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    if command -v dnf &> /dev/null; then
        echo "Detected Amazon Linux/Fedora"
        sudo dnf install -y portaudio-devel python3-devel
    elif command -v apt-get &> /dev/null; then
        echo "Detected Ubuntu/Debian"
        sudo apt-get update
        sudo apt-get install -y portaudio19-dev python3-dev
    else
        echo "⚠ Unknown Linux distribution. You may need to install PortAudio manually."
    fi
elif [[ "$OSTYPE" == "darwin"* ]]; then
    echo "Detected macOS"
    if command -v brew &> /dev/null; then
        brew install portaudio
    else
        echo "⚠ Homebrew not found. Please install PortAudio manually."
    fi
fi
echo "✓ System dependencies installed"
echo ""

# Install Python dependencies
echo "[4/5] Installing Python dependencies..."
pip3 install -r requirements.txt
if [ $? -eq 0 ]; then
    echo "✓ All Python packages installed successfully"
else
    echo "⚠ Some packages failed to install. Trying alternatives..."
    pip3 install SpeechRecognition pyttsx3 googletrans==4.0.0-rc1 requests
fi
echo ""

# Test installation
echo "[5/5] Testing installation..."
python3 -c "import speech_recognition; import pyttsx3; print('✓ Core modules loaded successfully')"
echo ""

echo "================================================"
echo "  Installation Complete!"
echo "================================================"
echo ""
echo "To start Jackron, run:"
echo "  python3 jackron_agent.py"
echo ""
echo "For help, see: JACKRON_README.md"
echo "================================================"

#!/bin/bash
# Setup script for Jackron AI Agent

echo "=========================================="
echo "  Jackron AI Agent - Setup"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version

if [ $? -ne 0 ]; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

echo ""
echo "Installing system dependencies..."

# Detect OS
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "Detected Linux"
    sudo apt-get update
    sudo apt-get install -y portaudio19-dev python3-pyaudio espeak ffmpeg
elif [[ "$OSTYPE" == "darwin"* ]]; then
    echo "Detected macOS"
    brew install portaudio
else
    echo "Detected Windows or other OS"
    echo "Please install dependencies manually"
fi

echo ""
echo "Installing Python packages..."
pip3 install --upgrade pip
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "Error: Failed to install Python packages"
    exit 1
fi

echo ""
echo "Creating configuration file..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "Created .env file. Please edit it and add your API keys."
else
    echo ".env file already exists"
fi

echo ""
echo "Creating directories..."
mkdir -p logs data

echo ""
echo "Making run script executable..."
chmod +x run_jackron.py

echo ""
echo "=========================================="
echo "  Setup Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Edit .env file and add your OpenAI API key"
echo "2. Run: python3 run_jackron.py"
echo ""
echo "For more information, see JACKRON_README.md"
echo ""

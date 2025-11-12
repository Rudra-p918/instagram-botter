#!/usr/bin/env python3
"""
Jackron Launcher - Easy start script for Jackron AI Agent
"""

import os
import sys
import subprocess

def check_dependencies():
    """Check if all required packages are installed"""
    required_packages = [
        'speech_recognition',
        'pyttsx3',
        'googletrans',
        'requests'
    ]

    missing = []
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing.append(package)

    return missing

def install_dependencies(missing):
    """Install missing dependencies"""
    print("Installing missing dependencies...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install",
            "SpeechRecognition", "pyttsx3", "googletrans==4.0.0-rc1", "requests"
        ])
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("✗ Failed to install dependencies")
        return False

def main():
    """Main launcher function"""
    print("\n" + "="*60)
    print("  🚀 JACKRON AI AGENT LAUNCHER")
    print("="*60 + "\n")

    # Check dependencies
    print("Checking dependencies...")
    missing = check_dependencies()

    if missing:
        print(f"Missing packages: {', '.join(missing)}")
        response = input("Install missing dependencies? (y/n): ")
        if response.lower() == 'y':
            if not install_dependencies(missing):
                print("\nPlease install dependencies manually:")
                print("  pip install -r requirements.txt")
                sys.exit(1)
        else:
            print("Cannot start without required dependencies")
            sys.exit(1)
    else:
        print("✓ All dependencies found")

    print("\n" + "="*60)
    print("  Starting Jackron AI Agent...")
    print("="*60 + "\n")

    # Launch the main agent
    try:
        from jackron_agent import main as jackron_main
        jackron_main()
    except KeyboardInterrupt:
        print("\n\nJackron launcher interrupted by user")
    except Exception as e:
        print(f"\n✗ Error starting Jackron: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

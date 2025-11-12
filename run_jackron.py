#!/usr/bin/env python3
"""
Quick launcher for Jackron AI Agent
"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from jackron_core import main

if __name__ == "__main__":
    main()

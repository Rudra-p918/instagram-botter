#!/usr/bin/env python3
"""
Test script for Jackron AI Agent components
"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test if all modules can be imported"""
    print("Testing imports...")
    
    try:
        import config
        print("✓ config module")
    except Exception as e:
        print(f"✗ config module: {e}")
        return False
    
    try:
        import language_handler
        print("✓ language_handler module")
    except Exception as e:
        print(f"✗ language_handler module: {e}")
        return False
    
    try:
        import device_controller
        print("✓ device_controller module")
    except Exception as e:
        print(f"✗ device_controller module: {e}")
        return False
    
    try:
        import voice_interface
        print("✓ voice_interface module")
    except Exception as e:
        print(f"✗ voice_interface module: {e}")
        return False
    
    try:
        import jackron_core
        print("✓ jackron_core module")
    except Exception as e:
        print(f"✗ jackron_core module: {e}")
        return False
    
    return True

def test_language_handler():
    """Test language handler"""
    print("\nTesting language handler...")
    
    try:
        from language_handler import language_handler
        
        # Test language detection
        result = language_handler.detect_language("Hello world")
        print(f"✓ Language detection: {result}")
        
        # Test translation
        text = language_handler.translate_text("Hello", "hi")
        print(f"✓ Translation: {text}")
        
        # Test greeting
        greeting = language_handler.get_greeting()
        print(f"✓ Greeting: {greeting}")
        
        return True
    except Exception as e:
        print(f"✗ Language handler test failed: {e}")
        return False

def test_device_controller():
    """Test device controller"""
    print("\nTesting device controller...")
    
    try:
        from device_controller import device_controller
        
        # Test system info
        result = device_controller.get_system_info()
        if result['success']:
            print(f"✓ System info: {result['info']['system']}")
        else:
            print(f"✗ System info failed")
        
        # Test screen size
        result = device_controller.get_screen_size()
        if result['success']:
            print(f"✓ Screen size: {result['width']}x{result['height']}")
        else:
            print(f"✗ Screen size failed")
        
        return True
    except Exception as e:
        print(f"✗ Device controller test failed: {e}")
        return False

def test_config():
    """Test configuration"""
    print("\nTesting configuration...")
    
    try:
        from config import config
        
        print(f"✓ Agent name: {config.AGENT_NAME}")
        print(f"✓ Wake word: {config.WAKE_WORD}")
        print(f"✓ Supported languages: {list(config.SUPPORTED_LANGUAGES.keys())}")
        
        if config.OPENAI_API_KEY:
            print(f"✓ OpenAI API key configured")
        else:
            print(f"⚠ OpenAI API key not configured (limited functionality)")
        
        return True
    except Exception as e:
        print(f"✗ Config test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("="*60)
    print("  Jackron AI Agent - Component Tests")
    print("="*60)
    print()
    
    results = []
    
    results.append(("Imports", test_imports()))
    results.append(("Configuration", test_config()))
    results.append(("Language Handler", test_language_handler()))
    results.append(("Device Controller", test_device_controller()))
    
    print("\n" + "="*60)
    print("  Test Results")
    print("="*60)
    
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{name:20s} {status}")
    
    all_passed = all(result for _, result in results)
    
    print("\n" + "="*60)
    if all_passed:
        print("  All tests passed! ✓")
        print("  You can now run: python3 run_jackron.py")
    else:
        print("  Some tests failed. Please check the errors above.")
    print("="*60)
    print()
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())

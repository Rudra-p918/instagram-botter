"""
Jackron AI Agent - Core Module
Main AI agent with command processing and AI integration
"""
import os
import sys
import logging
import json
from typing import Optional, Dict, Any
from datetime import datetime
import requests

from config import config
from language_handler import language_handler
from voice_interface import voice_interface
from device_controller import device_controller

# Setup logging
logging.basicConfig(
    level=getattr(logging, config.LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(config.LOG_FILE),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class JackronAgent:
    """Main AI Agent class"""
    
    def __init__(self):
        self.name = config.AGENT_NAME
        self.is_active = False
        self.conversation_history = []
        
        # Initialize OpenAI if API key is available
        self.openai_client = None
        if config.USE_OPENAI and config.OPENAI_API_KEY:
            try:
                from openai import OpenAI
                self.openai_client = OpenAI(api_key=config.OPENAI_API_KEY)
                logger.info("OpenAI client initialized")
            except Exception as e:
                logger.warning(f"Could not initialize OpenAI: {e}")
        
        logger.info(f"{self.name} initialized")
    
    def start(self):
        """Start the AI agent"""
        self.is_active = True
        logger.info(f"{self.name} started")
        
        # Greet the user
        greeting = language_handler.get_greeting()
        voice_interface.speak(greeting)
        
        print(f"\n{'='*60}")
        print(f"  {self.name} AI Agent - Voice Controlled Assistant")
        print(f"{'='*60}")
        print(f"\nSupported Languages: English, Hindi, Gujarati")
        print(f"Wake Word: '{config.WAKE_WORD}'")
        print(f"\nCommands:")
        print(f"  - Say '{config.WAKE_WORD}' to activate")
        print(f"  - Say 'exit' or 'quit' to stop")
        print(f"  - Say 'help' for available commands")
        print(f"{'='*60}\n")
    
    def stop(self):
        """Stop the AI agent"""
        self.is_active = False
        logger.info(f"{self.name} stopped")
        
        farewell = language_handler.format_response("Goodbye! Have a great day!")
        voice_interface.speak(farewell)
    
    def process_command(self, command: str) -> str:
        """
        Process a voice command
        
        Args:
            command: Voice command text
            
        Returns:
            Response text
        """
        try:
            # Process multilingual input
            processed = language_handler.process_multilingual_input(command)
            original_lang = processed['language']
            english_command = processed['english']
            
            logger.info(f"Processing command ({original_lang}): {command}")
            logger.info(f"English translation: {english_command}")
            
            # Check for language switch command
            new_lang = language_handler.is_language_switch_command(command)
            if new_lang:
                language_handler.set_current_language(new_lang)
                response = f"Language switched to {config.SUPPORTED_LANGUAGES[new_lang]}"
                return language_handler.format_response(response, new_lang)
            
            # Check for exit command
            if any(word in english_command.lower() for word in ['exit', 'quit', 'goodbye', 'bye']):
                self.is_active = False
                return language_handler.format_response("Goodbye! Have a great day!", original_lang)
            
            # Check for help command
            if 'help' in english_command.lower():
                return self._get_help_message(original_lang)
            
            # Process specific commands
            response = self._execute_command(english_command)
            
            # If no specific command matched, use AI to generate response
            if not response:
                response = self._generate_ai_response(english_command)
            
            # Translate response to original language
            translated_response = language_handler.format_response(response, original_lang)
            
            return translated_response
            
        except Exception as e:
            logger.error(f"Error processing command: {e}")
            return language_handler.get_error_message('command_failed')
    
    def _execute_command(self, command: str) -> Optional[str]:
        """
        Execute specific commands
        
        Args:
            command: Command in English
            
        Returns:
            Response text or None if no command matched
        """
        command_lower = command.lower()
        
        # File operations
        if 'create file' in command_lower or 'make file' in command_lower:
            return self._handle_file_creation(command)
        
        if 'read file' in command_lower or 'open file' in command_lower:
            return self._handle_file_reading(command)
        
        if 'delete file' in command_lower or 'remove file' in command_lower:
            return self._handle_file_deletion(command)
        
        if 'list files' in command_lower or 'show files' in command_lower:
            return self._handle_list_directory(command)
        
        # Application control
        if 'open' in command_lower and any(app in command_lower for app in ['chrome', 'firefox', 'notepad', 'calculator', 'browser']):
            return self._handle_open_app(command)
        
        if 'close' in command_lower and any(app in command_lower for app in ['chrome', 'firefox', 'notepad', 'calculator']):
            return self._handle_close_app(command)
        
        # System information
        if 'system info' in command_lower or 'system status' in command_lower:
            return self._handle_system_info()
        
        if 'battery' in command_lower:
            return self._handle_battery_status()
        
        if 'running apps' in command_lower or 'running processes' in command_lower:
            return self._handle_running_apps()
        
        # Web operations
        if 'search' in command_lower or 'google' in command_lower:
            return self._handle_web_search(command)
        
        if 'open website' in command_lower or 'browse' in command_lower:
            return self._handle_open_url(command)
        
        # Volume control
        if 'volume' in command_lower:
            return self._handle_volume_control(command)
        
        # Screenshot
        if 'screenshot' in command_lower or 'capture screen' in command_lower:
            return self._handle_screenshot()
        
        # Time and date
        if 'time' in command_lower or 'what time' in command_lower:
            return self._handle_time()
        
        if 'date' in command_lower or 'what date' in command_lower:
            return self._handle_date()
        
        # Weather (requires API)
        if 'weather' in command_lower:
            return self._handle_weather(command)
        
        return None
    
    def _handle_file_creation(self, command: str) -> str:
        """Handle file creation command"""
        # Extract file name from command
        words = command.split()
        if 'named' in words or 'called' in words:
            idx = words.index('named') if 'named' in words else words.index('called')
            if idx + 1 < len(words):
                filename = words[idx + 1]
                result = device_controller.create_file(filename)
                if result['success']:
                    return f"File {filename} created successfully"
                else:
                    return f"Failed to create file: {result.get('error', 'Unknown error')}"
        
        return "Please specify a file name"
    
    def _handle_file_reading(self, command: str) -> str:
        """Handle file reading command"""
        words = command.split()
        if 'named' in words or 'called' in words:
            idx = words.index('named') if 'named' in words else words.index('called')
            if idx + 1 < len(words):
                filename = words[idx + 1]
                result = device_controller.read_file(filename)
                if result['success']:
                    content = result['content'][:200]  # First 200 chars
                    return f"File content: {content}..."
                else:
                    return f"Failed to read file: {result.get('error', 'Unknown error')}"
        
        return "Please specify a file name"
    
    def _handle_file_deletion(self, command: str) -> str:
        """Handle file deletion command"""
        words = command.split()
        if 'named' in words or 'called' in words:
            idx = words.index('named') if 'named' in words else words.index('called')
            if idx + 1 < len(words):
                filename = words[idx + 1]
                
                if config.SAFE_MODE:
                    return f"Safe mode is on. Please confirm deletion of {filename}"
                
                result = device_controller.delete_file(filename)
                if result['success']:
                    return f"File {filename} deleted successfully"
                else:
                    return f"Failed to delete file: {result.get('error', 'Unknown error')}"
        
        return "Please specify a file name"
    
    def _handle_list_directory(self, command: str) -> str:
        """Handle list directory command"""
        result = device_controller.list_directory()
        if result['success']:
            items = result['items'][:5]  # First 5 items
            item_names = [item['name'] for item in items]
            return f"Directory contains: {', '.join(item_names)}"
        else:
            return f"Failed to list directory: {result.get('error', 'Unknown error')}"
    
    def _handle_open_app(self, command: str) -> str:
        """Handle open application command"""
        app_map = {
            'chrome': 'google-chrome',
            'firefox': 'firefox',
            'notepad': 'notepad' if device_controller.system == 'Windows' else 'gedit',
            'calculator': 'calc' if device_controller.system == 'Windows' else 'gnome-calculator',
            'browser': 'google-chrome'
        }
        
        for app_name, app_cmd in app_map.items():
            if app_name in command.lower():
                result = device_controller.open_application(app_cmd)
                if result['success']:
                    return f"Opening {app_name}"
                else:
                    return f"Failed to open {app_name}: {result.get('error', 'Unknown error')}"
        
        return "Application not recognized"
    
    def _handle_close_app(self, command: str) -> str:
        """Handle close application command"""
        app_map = {
            'chrome': 'chrome',
            'firefox': 'firefox',
            'notepad': 'notepad',
            'calculator': 'calc'
        }
        
        for app_name, app_process in app_map.items():
            if app_name in command.lower():
                result = device_controller.close_application(app_process)
                if result['success']:
                    return f"Closed {app_name}"
                else:
                    return f"Failed to close {app_name}: {result.get('error', 'Unknown error')}"
        
        return "Application not recognized"
    
    def _handle_system_info(self) -> str:
        """Handle system information request"""
        result = device_controller.get_system_info()
        if result['success']:
            info = result['info']
            return (f"System: {info['system']}, "
                   f"CPU: {info['cpu_percent']}%, "
                   f"Memory: {info['memory_percent']}%, "
                   f"Disk: {info['disk_percent']}%")
        else:
            return "Failed to get system information"
    
    def _handle_battery_status(self) -> str:
        """Handle battery status request"""
        result = device_controller.get_battery_status()
        if result['success']:
            status = "charging" if result['plugged'] else "discharging"
            return f"Battery at {result['percent']}%, {status}"
        else:
            return "Battery information not available"
    
    def _handle_running_apps(self) -> str:
        """Handle running applications request"""
        result = device_controller.list_running_apps()
        if result['success']:
            count = result['count']
            return f"There are {count} processes running"
        else:
            return "Failed to get running applications"
    
    def _handle_web_search(self, command: str) -> str:
        """Handle web search command"""
        # Extract search query
        words = command.lower().split()
        if 'search' in words or 'google' in words:
            keyword = 'search' if 'search' in words else 'google'
            idx = words.index(keyword)
            query = ' '.join(words[idx + 1:])
            
            if query:
                result = device_controller.search_web(query)
                if result['success']:
                    return f"Searching for {query}"
                else:
                    return "Failed to perform search"
        
        return "Please specify what to search for"
    
    def _handle_open_url(self, command: str) -> str:
        """Handle open URL command"""
        # Extract URL from command
        words = command.split()
        for word in words:
            if 'http' in word or '.com' in word or '.org' in word:
                result = device_controller.open_url(word)
                if result['success']:
                    return f"Opening {word}"
                else:
                    return "Failed to open URL"
        
        return "Please specify a valid URL"
    
    def _handle_volume_control(self, command: str) -> str:
        """Handle volume control command"""
        words = command.split()
        
        # Look for volume level
        for word in words:
            if word.isdigit():
                level = int(word)
                result = device_controller.set_volume(level)
                if result['success']:
                    return f"Volume set to {level}%"
                else:
                    return "Failed to set volume"
        
        # Handle relative commands
        if 'up' in command.lower() or 'increase' in command.lower():
            return "Increasing volume"
        elif 'down' in command.lower() or 'decrease' in command.lower():
            return "Decreasing volume"
        
        return "Please specify volume level"
    
    def _handle_screenshot(self) -> str:
        """Handle screenshot command"""
        result = device_controller.take_screenshot()
        if result['success']:
            return f"Screenshot saved to {result['path']}"
        else:
            return "Failed to take screenshot"
    
    def _handle_time(self) -> str:
        """Handle time request"""
        now = datetime.now()
        return f"The time is {now.strftime('%I:%M %p')}"
    
    def _handle_date(self) -> str:
        """Handle date request"""
        now = datetime.now()
        return f"Today is {now.strftime('%A, %B %d, %Y')}"
    
    def _handle_weather(self, command: str) -> str:
        """Handle weather request (requires API)"""
        # This is a placeholder - you would need to integrate a weather API
        return "Weather information requires API integration. Please set up a weather API key."
    
    def _generate_ai_response(self, command: str) -> str:
        """
        Generate AI response using OpenAI or fallback
        
        Args:
            command: User command
            
        Returns:
            AI-generated response
        """
        if self.openai_client:
            try:
                # Add to conversation history
                self.conversation_history.append({
                    "role": "user",
                    "content": command
                })
                
                # Keep only last 10 messages
                if len(self.conversation_history) > 10:
                    self.conversation_history = self.conversation_history[-10:]
                
                # Generate response
                response = self.openai_client.chat.completions.create(
                    model=config.OPENAI_MODEL,
                    messages=[
                        {"role": "system", "content": config.SYSTEM_PROMPT},
                        *self.conversation_history
                    ],
                    max_tokens=config.MAX_TOKENS,
                    temperature=config.TEMPERATURE
                )
                
                ai_response = response.choices[0].message.content
                
                # Add to history
                self.conversation_history.append({
                    "role": "assistant",
                    "content": ai_response
                })
                
                return ai_response
                
            except Exception as e:
                logger.error(f"Error generating AI response: {e}")
                return self._fallback_response(command)
        else:
            return self._fallback_response(command)
    
    def _fallback_response(self, command: str) -> str:
        """Fallback response when AI is not available"""
        responses = [
            "I understand you said: " + command,
            "I'm processing your request",
            "Let me help you with that",
            "I'm here to assist you"
        ]
        
        import random
        return random.choice(responses)
    
    def _get_help_message(self, lang_code: str) -> str:
        """Get help message"""
        help_text = f"""
{self.name} AI Agent - Available Commands:

File Operations:
- Create file named [filename]
- Read file named [filename]
- Delete file named [filename]
- List files

Application Control:
- Open [chrome/firefox/notepad/calculator]
- Close [application name]
- Show running apps

System Information:
- System info
- Battery status
- What time is it
- What's the date

Web Operations:
- Search for [query]
- Open website [url]

Other:
- Take screenshot
- Set volume to [level]
- Switch to [English/Hindi/Gujarati]
- Help
- Exit
"""
        return language_handler.format_response(help_text, lang_code)
    
    def run_interactive(self):
        """Run in interactive mode with voice commands"""
        self.start()
        
        try:
            while self.is_active:
                print(f"\n[{self.name}] Listening for wake word...")
                
                # Listen for wake word
                if voice_interface.listen_for_wake_word():
                    print(f"[{self.name}] Activated! Listening for command...")
                    
                    # Listen for command
                    command = voice_interface.listen(timeout=10)
                    
                    if command:
                        print(f"[You] {command}")
                        
                        # Process command
                        response = self.process_command(command)
                        
                        print(f"[{self.name}] {response}")
                        
                        # Speak response
                        voice_interface.speak(response)
                    else:
                        error_msg = language_handler.get_error_message('recognition_error')
                        voice_interface.speak(error_msg)
                        
        except KeyboardInterrupt:
            print("\n\nInterrupted by user")
        finally:
            self.stop()
    
    def run_text_mode(self):
        """Run in text mode (no voice)"""
        self.start()
        
        try:
            while self.is_active:
                command = input(f"\n[You] ")
                
                if command.strip():
                    response = self.process_command(command)
                    print(f"[{self.name}] {response}")
                    
        except KeyboardInterrupt:
            print("\n\nInterrupted by user")
        finally:
            self.stop()

def main():
    """Main entry point"""
    print(f"\n{'='*60}")
    print(f"  {config.AGENT_NAME} AI Agent")
    print(f"{'='*60}\n")
    
    # Check for OpenAI API key
    if not config.OPENAI_API_KEY:
        print("⚠️  Warning: OPENAI_API_KEY not set")
        print("   Set it in .env file or environment variable for AI features")
        print("   The agent will work with limited functionality\n")
    
    # Ask for mode
    print("Select mode:")
    print("1. Voice Mode (with microphone)")
    print("2. Text Mode (keyboard input)")
    
    choice = input("\nEnter choice (1 or 2): ").strip()
    
    # Create agent
    agent = JackronAgent()
    
    if choice == "1":
        # Test microphone
        print("\nTesting microphone...")
        if voice_interface.test_microphone():
            print("✓ Microphone working\n")
            agent.run_interactive()
        else:
            print("✗ Microphone not working. Switching to text mode.\n")
            agent.run_text_mode()
    else:
        agent.run_text_mode()

if __name__ == "__main__":
    main()

"""
Device Controller for Jackron AI Agent
Handles system operations and device access
"""
import os
import sys
import logging
import subprocess
import platform
import psutil
import pyautogui
from pathlib import Path
from typing import Optional, Dict, List, Any
from datetime import datetime
from config import config

logger = logging.getLogger(__name__)

class DeviceController:
    """Handles device control and system operations"""
    
    def __init__(self):
        self.system = platform.system()
        self.platform = platform.platform()
        logger.info(f"Device controller initialized on {self.system}")
    
    # ==================== File Operations ====================
    
    def create_file(self, file_path: str, content: str = "") -> Dict[str, Any]:
        """Create a new file"""
        if not config.ALLOW_FILE_OPERATIONS:
            return {"success": False, "error": "File operations disabled"}
        
        try:
            path = Path(file_path).expanduser()
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
            logger.info(f"Created file: {path}")
            return {"success": True, "path": str(path)}
        except Exception as e:
            logger.error(f"Error creating file: {e}")
            return {"success": False, "error": str(e)}
    
    def read_file(self, file_path: str) -> Dict[str, Any]:
        """Read file contents"""
        if not config.ALLOW_FILE_OPERATIONS:
            return {"success": False, "error": "File operations disabled"}
        
        try:
            path = Path(file_path).expanduser()
            content = path.read_text()
            logger.info(f"Read file: {path}")
            return {"success": True, "content": content, "path": str(path)}
        except Exception as e:
            logger.error(f"Error reading file: {e}")
            return {"success": False, "error": str(e)}
    
    def delete_file(self, file_path: str) -> Dict[str, Any]:
        """Delete a file"""
        if not config.ALLOW_FILE_OPERATIONS:
            return {"success": False, "error": "File operations disabled"}
        
        try:
            path = Path(file_path).expanduser()
            if path.is_file():
                path.unlink()
                logger.info(f"Deleted file: {path}")
                return {"success": True, "path": str(path)}
            else:
                return {"success": False, "error": "File not found"}
        except Exception as e:
            logger.error(f"Error deleting file: {e}")
            return {"success": False, "error": str(e)}
    
    def list_directory(self, dir_path: str = ".") -> Dict[str, Any]:
        """List contents of a directory"""
        if not config.ALLOW_FILE_OPERATIONS:
            return {"success": False, "error": "File operations disabled"}
        
        try:
            path = Path(dir_path).expanduser()
            items = []
            
            for item in path.iterdir():
                items.append({
                    "name": item.name,
                    "type": "directory" if item.is_dir() else "file",
                    "size": item.stat().st_size if item.is_file() else 0,
                    "modified": datetime.fromtimestamp(item.stat().st_mtime).isoformat()
                })
            
            logger.info(f"Listed directory: {path}")
            return {"success": True, "path": str(path), "items": items}
        except Exception as e:
            logger.error(f"Error listing directory: {e}")
            return {"success": False, "error": str(e)}
    
    def search_files(self, pattern: str, directory: str = ".", recursive: bool = True) -> Dict[str, Any]:
        """Search for files matching a pattern"""
        if not config.ALLOW_FILE_OPERATIONS:
            return {"success": False, "error": "File operations disabled"}
        
        try:
            path = Path(directory).expanduser()
            
            if recursive:
                files = list(path.rglob(pattern))
            else:
                files = list(path.glob(pattern))
            
            results = [str(f) for f in files]
            logger.info(f"Found {len(results)} files matching '{pattern}'")
            return {"success": True, "files": results, "count": len(results)}
        except Exception as e:
            logger.error(f"Error searching files: {e}")
            return {"success": False, "error": str(e)}
    
    # ==================== Application Control ====================
    
    def open_application(self, app_name: str) -> Dict[str, Any]:
        """Open an application"""
        if not config.ALLOW_APP_CONTROL:
            return {"success": False, "error": "App control disabled"}
        
        try:
            if self.system == "Windows":
                os.startfile(app_name)
            elif self.system == "Darwin":  # macOS
                subprocess.Popen(["open", "-a", app_name])
            else:  # Linux
                subprocess.Popen([app_name])
            
            logger.info(f"Opened application: {app_name}")
            return {"success": True, "app": app_name}
        except Exception as e:
            logger.error(f"Error opening application: {e}")
            return {"success": False, "error": str(e)}
    
    def close_application(self, app_name: str) -> Dict[str, Any]:
        """Close an application"""
        if not config.ALLOW_APP_CONTROL:
            return {"success": False, "error": "App control disabled"}
        
        try:
            killed = 0
            for proc in psutil.process_iter(['name']):
                if app_name.lower() in proc.info['name'].lower():
                    proc.terminate()
                    killed += 1
            
            logger.info(f"Closed {killed} instances of {app_name}")
            return {"success": True, "app": app_name, "killed": killed}
        except Exception as e:
            logger.error(f"Error closing application: {e}")
            return {"success": False, "error": str(e)}
    
    def list_running_apps(self) -> Dict[str, Any]:
        """List running applications"""
        try:
            processes = []
            for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
                try:
                    processes.append({
                        "pid": proc.info['pid'],
                        "name": proc.info['name'],
                        "cpu": proc.info['cpu_percent'],
                        "memory": proc.info['memory_percent']
                    })
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
            
            return {"success": True, "processes": processes, "count": len(processes)}
        except Exception as e:
            logger.error(f"Error listing applications: {e}")
            return {"success": False, "error": str(e)}
    
    # ==================== System Commands ====================
    
    def execute_command(self, command: str) -> Dict[str, Any]:
        """Execute a system command"""
        if not config.ALLOW_SYSTEM_COMMANDS:
            return {"success": False, "error": "System commands disabled"}
        
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            logger.info(f"Executed command: {command}")
            return {
                "success": result.returncode == 0,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "returncode": result.returncode
            }
        except subprocess.TimeoutExpired:
            return {"success": False, "error": "Command timed out"}
        except Exception as e:
            logger.error(f"Error executing command: {e}")
            return {"success": False, "error": str(e)}
    
    # ==================== System Information ====================
    
    def get_system_info(self) -> Dict[str, Any]:
        """Get system information"""
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            info = {
                "system": self.system,
                "platform": self.platform,
                "processor": platform.processor(),
                "cpu_count": psutil.cpu_count(),
                "cpu_percent": cpu_percent,
                "memory_total": memory.total,
                "memory_available": memory.available,
                "memory_percent": memory.percent,
                "disk_total": disk.total,
                "disk_used": disk.used,
                "disk_free": disk.free,
                "disk_percent": disk.percent
            }
            
            return {"success": True, "info": info}
        except Exception as e:
            logger.error(f"Error getting system info: {e}")
            return {"success": False, "error": str(e)}
    
    def get_battery_status(self) -> Dict[str, Any]:
        """Get battery status"""
        try:
            battery = psutil.sensors_battery()
            
            if battery:
                return {
                    "success": True,
                    "percent": battery.percent,
                    "plugged": battery.power_plugged,
                    "time_left": battery.secsleft if battery.secsleft != psutil.POWER_TIME_UNLIMITED else None
                }
            else:
                return {"success": False, "error": "No battery found"}
        except Exception as e:
            logger.error(f"Error getting battery status: {e}")
            return {"success": False, "error": str(e)}
    
    def get_network_info(self) -> Dict[str, Any]:
        """Get network information"""
        try:
            net_io = psutil.net_io_counters()
            
            info = {
                "bytes_sent": net_io.bytes_sent,
                "bytes_recv": net_io.bytes_recv,
                "packets_sent": net_io.packets_sent,
                "packets_recv": net_io.packets_recv
            }
            
            return {"success": True, "info": info}
        except Exception as e:
            logger.error(f"Error getting network info: {e}")
            return {"success": False, "error": str(e)}
    
    # ==================== Screen Control ====================
    
    def take_screenshot(self, save_path: Optional[str] = None) -> Dict[str, Any]:
        """Take a screenshot"""
        try:
            screenshot = pyautogui.screenshot()
            
            if save_path:
                path = Path(save_path).expanduser()
                screenshot.save(path)
                logger.info(f"Screenshot saved to: {path}")
                return {"success": True, "path": str(path)}
            else:
                # Save to temp location
                temp_path = config.DATA_DIR / f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                screenshot.save(temp_path)
                logger.info(f"Screenshot saved to: {temp_path}")
                return {"success": True, "path": str(temp_path)}
        except Exception as e:
            logger.error(f"Error taking screenshot: {e}")
            return {"success": False, "error": str(e)}
    
    def get_screen_size(self) -> Dict[str, Any]:
        """Get screen size"""
        try:
            size = pyautogui.size()
            return {"success": True, "width": size.width, "height": size.height}
        except Exception as e:
            logger.error(f"Error getting screen size: {e}")
            return {"success": False, "error": str(e)}
    
    # ==================== Volume Control ====================
    
    def set_volume(self, level: int) -> Dict[str, Any]:
        """Set system volume (0-100)"""
        if not config.ALLOW_SYSTEM_COMMANDS:
            return {"success": False, "error": "System commands disabled"}
        
        try:
            level = max(0, min(100, level))  # Clamp between 0-100
            
            if self.system == "Windows":
                # Windows volume control
                from ctypes import cast, POINTER
                from comtypes import CLSCTX_ALL
                from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
                
                devices = AudioUtilities.GetSpeakers()
                interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
                volume = cast(interface, POINTER(IAudioEndpointVolume))
                volume.SetMasterVolumeLevelScalar(level / 100, None)
            elif self.system == "Darwin":  # macOS
                subprocess.run(["osascript", "-e", f"set volume output volume {level}"])
            else:  # Linux
                subprocess.run(["amixer", "set", "Master", f"{level}%"])
            
            logger.info(f"Volume set to {level}%")
            return {"success": True, "level": level}
        except Exception as e:
            logger.error(f"Error setting volume: {e}")
            return {"success": False, "error": str(e)}
    
    # ==================== Web Browser ====================
    
    def open_url(self, url: str) -> Dict[str, Any]:
        """Open URL in default browser"""
        try:
            import webbrowser
            webbrowser.open(url)
            logger.info(f"Opened URL: {url}")
            return {"success": True, "url": url}
        except Exception as e:
            logger.error(f"Error opening URL: {e}")
            return {"success": False, "error": str(e)}
    
    def search_web(self, query: str, engine: str = "google") -> Dict[str, Any]:
        """Search the web"""
        try:
            import webbrowser
            
            engines = {
                "google": f"https://www.google.com/search?q={query}",
                "bing": f"https://www.bing.com/search?q={query}",
                "duckduckgo": f"https://duckduckgo.com/?q={query}"
            }
            
            url = engines.get(engine.lower(), engines["google"])
            webbrowser.open(url)
            
            logger.info(f"Searched web for: {query}")
            return {"success": True, "query": query, "engine": engine}
        except Exception as e:
            logger.error(f"Error searching web: {e}")
            return {"success": False, "error": str(e)}

# Create a global device controller instance
device_controller = DeviceController()

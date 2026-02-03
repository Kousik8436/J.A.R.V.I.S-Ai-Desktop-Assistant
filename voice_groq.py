import os
import sys
import json
import subprocess
import webbrowser
import psutil
import pyautogui
import time
import shutil
import glob
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from RealtimeSTT import AudioToTextRecorder
import pyttsx3
import requests


def speak_text(text):
    """Simple TTS function"""
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        if voices:
            engine.setProperty('voice', voices[0].id)
        engine.setProperty('rate', 180)
        engine.setProperty('volume', 1.0)
        engine.say(text)
        engine.runAndWait()
        del engine
    except Exception as e:
        print(f"TTS Error: {e}")


# ============= IN-APP CONTROL FUNCTIONS =============

def youtube_search_and_play(query):
    """Search and play specific video on YouTube"""
    try:
        print(f"[DEBUG] Searching YouTube for: {query}")
        
        # Open YouTube search results directly via URL
        search_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
        webbrowser.open(search_url)
        print(f"[DEBUG] Opened YouTube search: {search_url}")
        time.sleep(3)  # Wait for page to load
        
        print(f"[DEBUG] Attempting to click first video...")
        
        # Try clicking the first video result with better coordinates
        # YouTube thumbnails typically appear on the left side of the screen
        success = False
        attempts = [
            (200, 200),   # Top left thumbnail area
            (150, 180),   # Further top left
            (250, 220),   # Slightly right of top left
            (180, 250),   # Middle left
            (300, 180),   # More towards center
            (400, 300),   # Center area
        ]
        
        for i, (x, y) in enumerate(attempts):
            try:
                print(f"[DEBUG] Trying click at ({x}, {y})")
                pyautogui.click(x, y)
                time.sleep(1.5)
                success = True
                print(f"[DEBUG] Successfully clicked video at ({x}, {y})")
                break
            except Exception as e:
                print(f"[DEBUG] Click {i+1} failed: {e}")
                continue
        
        if success:
            print(f"[DEBUG] Successfully playing '{query}' on YouTube")
            return f"Successfully playing '{query}' on YouTube."
        else:
            print(f"[DEBUG] Could not click video, but search is open on YouTube")
            return f"Searched for '{query}' on YouTube. Video ready to play."
            
    except Exception as e:
        return f"Error searching YouTube: {str(e)}"


def youtube_pause_play():
    """Pause/play YouTube video"""
    try:
        pyautogui.press('k')  # YouTube pause/play shortcut
        print("[DEBUG] YouTube video play/pause toggled")
        return "Successfully toggled YouTube video play/pause."
    except Exception as e:
        return f"Error toggling video: {str(e)}"


def youtube_volume_up():
    """Increase YouTube volume"""
    try:
        pyautogui.press('up')
        print("[DEBUG] YouTube volume increased")
        return "Successfully increased YouTube volume."
    except Exception as e:
        return f"Error increasing volume: {str(e)}"


def youtube_volume_down():
    """Decrease YouTube volume"""
    try:
        pyautogui.press('down')
        print("[DEBUG] YouTube volume decreased")
        return "Successfully decreased YouTube volume."
    except Exception as e:
        return f"Error decreasing volume: {str(e)}"


def youtube_next_video():
    """Next video on YouTube"""
    try:
        pyautogui.hotkey('shift', 'n')
        print("[DEBUG] YouTube next video")
        return "Successfully skipped to next video."
    except Exception as e:
        return f"Error skipping video: {str(e)}"


def youtube_previous_video():
    """Previous video on YouTube"""
    try:
        pyautogui.hotkey('shift', 'p')
        print("[DEBUG] YouTube previous video")
        return "Successfully played previous video."
    except Exception as e:
        return f"Error playing previous video: {str(e)}"


def youtube_click_first_video():
    """Click the first video on YouTube search results or homepage"""
    try:
        # Try multiple common locations for first video
        video_locations = [
            (400, 300),   # Center area
            (350, 280),   # Left side
            (450, 320),   # Right side
            (400, 250),   # Higher up
            (320, 240),   # Top left video
            (400, 350),   # Lower center
        ]
        
        for x, y in video_locations:
            try:
                pyautogui.click(x, y)
                time.sleep(1)
                print(f"[DEBUG] Successfully clicked first video at ({x}, {y})")
                return "Successfully clicked first video."
            except:
                continue
                
        return "Could not click on video."
    except Exception as e:
        return f"Error: {str(e)}"


def youtube_fullscreen():
    """Toggle YouTube fullscreen"""
    try:
        pyautogui.press('f')
        print("[DEBUG] YouTube fullscreen toggled")
        return "Successfully toggled YouTube fullscreen."
    except Exception as e:
        return f"Error toggling fullscreen: {str(e)}"


def google_search(query):
    """Search on Google"""
    try:
        # Open Google search directly in browser
        search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        webbrowser.open(search_url)
        print(f"[DEBUG] Opened Google search URL: {search_url}")
        return f"Successfully searched for '{query}' on Google."
    except Exception as e:
        return f"Error searching on Google: {str(e)}"


def google_search_direct(query):
    """Direct Google search using search box"""
    try:
        # Go to Google first if not already there
        pyautogui.hotkey('ctrl', 'l')  # Focus address bar
        time.sleep(0.3)
        pyautogui.write("google.com")
        pyautogui.press('enter')
        time.sleep(2)
        
        # Click search box and search
        pyautogui.click(720, 300)  # Google search box center
        time.sleep(0.5)
        pyautogui.hotkey('ctrl', 'a')  # Select all
        pyautogui.write(query)
        pyautogui.press('enter')
        print(f"[DEBUG] Successfully searched for '{query}' on Google")
        return f"Successfully searched for '{query}' on Google."
    except Exception as e:
        return f"Error searching on Google: {str(e)}"


def facebook_post(message):
    """Post on Facebook"""
    try:
        # Click status box
        pyautogui.click(500, 300)  # Facebook status box
        time.sleep(0.5)
        pyautogui.write(message)
        time.sleep(0.5)
        # Click post button (approximate location)
        pyautogui.click(600, 400)
        print(f"[DEBUG] Successfully posted to Facebook: {message[:50]}...")
        return f"Successfully posted: '{message}' on Facebook."
    except Exception as e:
        return f"Error posting to Facebook: {str(e)}"


def notepad_write_text(text):
    """Write text in Notepad"""
    try:
        pyautogui.write(text)
        print(f"[DEBUG] Text written to Notepad: {text[:50]}...")
        return f"Successfully wrote text in Notepad."
    except Exception as e:
        return f"Error writing text to Notepad: {str(e)}"


def notepad_save_file(filename="document.txt"):
    """Save Notepad file"""
    try:
        pyautogui.hotkey('ctrl', 's')
        time.sleep(0.5)
        pyautogui.write(filename)
        pyautogui.press('enter')
        print(f"[DEBUG] Notepad file saved as '{filename}'")
        return f"Successfully saved file as '{filename}'."
    except Exception as e:
        return f"Error saving file: {str(e)}"


def calculator_calculate(expression):
    """Use Windows Calculator"""
    try:
        # Clear calculator
        pyautogui.press('delete')
        time.sleep(0.2)
        
        # Type expression (convert words to symbols)
        expr = expression.replace('plus', '+').replace('minus', '-').replace('times', '*').replace('into', '*').replace('divided by', '/')
        
        for char in expr:
            if char.isdigit() or char in '+-*/.=':
                pyautogui.press(char)
                time.sleep(0.1)
        
        pyautogui.press('enter')
        print(f"[DEBUG] Successfully calculated expression: {expression}")
        return f"Successfully calculated: {expression}"
    except Exception as e:
        return f"Error calculating expression: {str(e)}"


def chrome_new_tab():
    """Open new tab in Chrome"""
    try:
        pyautogui.hotkey('ctrl', 't')
        print("[DEBUG] New Chrome tab opened (Ctrl+T)")
        return "Successfully opened new Chrome tab."
    except Exception as e:
        return f"Error opening new tab: {str(e)}"


def chrome_go_to_url(url):
    """Navigate to URL in Chrome"""
    try:
        pyautogui.hotkey('ctrl', 'l')  # Focus address bar
        time.sleep(0.2)
        pyautogui.write(url)
        pyautogui.press('enter')
        print(f"[DEBUG] Navigated to {url}")
        return f"Successfully navigated to {url}."
    except Exception as e:
        return f"Error navigating to URL: {str(e)}"


def chrome_refresh():
    """Refresh Chrome page"""
    try:
        pyautogui.hotkey('ctrl', 'r')
        print("[DEBUG] Chrome page refresh (Ctrl+R)")
        return "Successfully refreshed page."
    except Exception as e:
        return f"Error refreshing page: {str(e)}"


def chrome_back():
    """Go back in Chrome"""
    try:
        pyautogui.hotkey('alt', 'left')
        print("[DEBUG] Chrome back button pressed (Alt+Left)")
        return "Successfully went back in Chrome."
    except Exception as e:
        return f"Error going back: {str(e)}"


def chrome_forward():
    """Go forward in Chrome"""
    try:
        pyautogui.hotkey('alt', 'right')
        print("[DEBUG] Chrome forward button pressed (Alt+Right)")
        return "Successfully went forward in Chrome."
    except Exception as e:
        return f"Error going forward: {str(e)}"


def spotify_play_pause():
    """Play/pause Spotify"""
    try:
        pyautogui.press('playpause')
        print("[DEBUG] Spotify play/pause toggled")
        return "Successfully toggled Spotify play/pause."
    except Exception as e:
        return f"Error toggling Spotify: {str(e)}"


def spotify_next_track():
    """Next track in Spotify"""
    try:
        pyautogui.press('nexttrack')
        print("[DEBUG] Spotify next track")
        return "Successfully skipped to next track."
    except Exception as e:
        return f"Error skipping track: {str(e)}"


def spotify_previous_track():
    """Previous track in Spotify"""
    try:
        pyautogui.press('prevtrack')
        print("[DEBUG] Spotify previous track")
        return "Successfully played previous track."
    except Exception as e:
        return f"Error playing previous track: {str(e)}"

def close_application(app_name):
    """Close a running application"""
    try:
        app_name = app_name.rstrip('.,!?;:').strip()
        app_name_lower = app_name.lower()
        killed_processes = []
        
        for proc in psutil.process_iter(['pid', 'name']):
            if app_name_lower in proc.info['name'].lower():
                try:
                    proc.kill()  # Use kill() instead of terminate() for reliability
                    killed_processes.append(proc.info['name'])
                    print(f"[DEBUG] Killed process: {proc.info['name']}")
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    pass
        
        if killed_processes:
            print(f"[DEBUG] Successfully closed applications: {killed_processes}")
            return f"Successfully closed {', '.join(killed_processes)}."
        else:
            return f"No running process found for {app_name}."
    except Exception as e:
        return f"Error closing {app_name}: {str(e)}"


def list_running_apps():
    """List all running applications"""
    try:
        apps = []
        for proc in psutil.process_iter(['name']):
            if proc.info['name'] not in apps and not proc.info['name'].startswith('System'):
                apps.append(proc.info['name'])
        
        app_list = ', '.join(apps[:15]) + "..." if len(apps) > 15 else ', '.join(apps)
        print(f"[DEBUG] Listed running applications: {app_list}")
        return f"Running apps: {app_list}"
    except Exception as e:
        return f"Error listing apps: {str(e)}"


def search_files(query, location=None):
    """Search for files on the system"""
    try:
        # Default to user's home directory if no location specified
        if not location:
            location = os.path.expanduser('~')
        
        results = []
        search_pattern = f"**/*{query}*"
        
        for file_path in Path(location).glob(search_pattern):
            if len(results) >= 10:  # Limit results
                break
            results.append(str(file_path))
        
        if results:
            return f"Found files: {', '.join([os.path.basename(f) for f in results])}"
        else:
            return f"No files found matching '{query}'."
    except Exception as e:
        return f"Error searching: {str(e)}"


def delete_file(file_path):
    """Delete a file or folder"""
    try:
        if os.path.isfile(file_path):
            os.remove(file_path)
            return f"Deleted file: {file_path}"
        elif os.path.isdir(file_path):
            shutil.rmtree(file_path)
            return f"Deleted folder: {file_path}"
        else:
            return f"File/folder not found: {file_path}"
    except Exception as e:
        return f"Error deleting: {str(e)}"


def copy_file(source, destination):
    """Copy file or folder"""
    try:
        if os.path.isfile(source):
            shutil.copy2(source, destination)
            return f"Copied file from {source} to {destination}"
        elif os.path.isdir(source):
            shutil.copytree(source, destination)
            return f"Copied folder from {source} to {destination}"
        else:
            return f"Source not found: {source}"
    except Exception as e:
        return f"Error copying: {str(e)}"


def move_file(source, destination):
    """Move file or folder"""
    try:
        shutil.move(source, destination)
        return f"Moved {source} to {destination}"
    except Exception as e:
        return f"Error moving: {str(e)}"


def get_system_info():
    """Get system information"""
    try:
        cpu_percent = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage(os.path.expanduser('~'))
        
        return f"CPU: {cpu_percent}%, RAM: {memory.percent}%, Disk: {disk.percent}% used"
    except Exception as e:
        return f"Error getting system info: {str(e)}"


def take_screenshot(filename="screenshot.png"):
    """Take a screenshot"""
    try:
        screenshot = pyautogui.screenshot()
        screenshot.save(filename)
        return f"Screenshot saved as {filename}"
    except Exception as e:
        return f"Error taking screenshot: {str(e)}"


def click_screen(x, y):
    """Click at specific coordinates"""
    try:
        pyautogui.click(x, y)
        return f"Clicked at coordinates ({x}, {y})"
    except Exception as e:
        return f"Error clicking: {str(e)}"


def type_text(text):
    """Type text on screen"""
    try:
        pyautogui.write(text)
        return f"Typed: {text}"
    except Exception as e:
        return f"Error typing: {str(e)}"


def press_key(key):
    """Press a keyboard key"""
    try:
        pyautogui.press(key)
        return f"Pressed key: {key}"
    except Exception as e:
        return f"Error pressing key: {str(e)}"


def run_command(command):
    """Run system command"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.stdout:
            return f"Command output: {result.stdout[:200]}..."
        elif result.stderr:
            return f"Command error: {result.stderr[:200]}..."
        else:
            return "Command executed successfully."
    except Exception as e:
        return f"Error running command: {str(e)}"


def open_folder(folder_path):
    """Open folder in file explorer"""
    try:
        if os.path.exists(folder_path):
            subprocess.run(f'explorer "{folder_path}"', shell=True)
            return f"Opened folder: {folder_path}"
        else:
            return f"Folder not found: {folder_path}"
    except Exception as e:
        return f"Error opening folder: {str(e)}"


def minimize_all_windows():
    """Minimize all windows"""
    try:
        pyautogui.hotkey('win', 'm')
        return "Minimized all windows"
    except Exception as e:
        return f"Error minimizing windows: {str(e)}"


def maximize_window():
    """Maximize current window"""
    try:
        pyautogui.hotkey('win', 'up')
        return "Maximized current window"
    except Exception as e:
        return f"Error maximizing window: {str(e)}"


def switch_window():
    """Switch between windows"""
    try:
        pyautogui.hotkey('alt', 'tab')
        return "Switched to next window"
    except Exception as e:
        return f"Error switching window: {str(e)}"


def lock_computer():
    """Lock the computer"""
    try:
        subprocess.run('rundll32.exe user32.dll,LockWorkStation', shell=True)
        return "Computer locked"
    except Exception as e:
        return f"Error locking computer: {str(e)}"


def shutdown_computer(delay=60):
    """Shutdown computer with delay"""
    try:
        subprocess.run(f'shutdown /s /t {delay}', shell=True)
        return f"Computer will shutdown in {delay} seconds"
    except Exception as e:
        return f"Error scheduling shutdown: {str(e)}"


def restart_computer(delay=60):
    """Restart computer with delay"""
    try:
        subprocess.run(f'shutdown /r /t {delay}', shell=True)
        return f"Computer will restart in {delay} seconds"
    except Exception as e:
        return f"Error scheduling restart: {str(e)}"


def close_tab():
    """Close current browser tab or window"""
    try:
        print("[DEBUG] Attempting to close tab/window...")
        # First try to close tab
        pyautogui.hotkey('ctrl', 'w')
        time.sleep(0.3)
        print("[DEBUG] Tab close command (Ctrl+W) sent successfully")
        return "Successfully closed current tab."
    except Exception as e:
        return f"Error closing tab: {str(e)}"


def close_browser():
    """Close entire browser"""
    try:
        print("[DEBUG] Attempting to close browser...")
        # Try to close browser window
        pyautogui.hotkey('alt', 'f4')  # Close window
        time.sleep(0.5)
        print("[DEBUG] Browser close command (Alt+F4) sent")
        return "Successfully closed browser."
    except Exception as e:
        return f"Error closing browser: {str(e)}"


def close_current_window():
    """Close current active window"""
    try:
        pyautogui.hotkey('alt', 'f4')
        print("[DEBUG] Current window closed (Alt+F4)")
        return "Successfully closed current window."
    except Exception as e:
        return f"Error closing window: {str(e)}"


def new_tab():
    """Open new browser tab"""
    try:
        pyautogui.hotkey('ctrl', 't')
        print("[DEBUG] New tab opened (Ctrl+T)")
        return "Successfully opened new tab."
    except Exception as e:
        return f"Error opening new tab: {str(e)}"


def play_youtube_music(query="music"):
    """Search and play music on YouTube"""
    try:
        # Open YouTube and search for music
        search_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
        webbrowser.open(search_url)
        time.sleep(2)
        # Click on first video (approximate coordinates)
        pyautogui.click(400, 300)  # Adjust coordinates as needed
        return f"Playing {query} on YouTube."
    except Exception as e:
        return f"Error playing music: {str(e)}"


def pause_video():
    """Pause/play current video"""
    try:
        pyautogui.press('space')
        return "Video paused/resumed."
    except Exception as e:
        return f"Error controlling video: {str(e)}"


def volume_up():
    """Increase volume"""
    try:
        pyautogui.press('volumeup')
        return "Volume increased."
    except Exception as e:
        return f"Error adjusting volume: {str(e)}"


def refresh_page():
    """Refresh current page"""
    try:
        pyautogui.hotkey('ctrl', 'r')
        return "Refreshed page."
    except Exception as e:
        return f"Error refreshing page: {str(e)}"


def create_folder(folder_path):
    """Create a new folder"""
    try:
        # If no path specified or just folder name, create on desktop
        if not folder_path or ('\\' not in folder_path and '/' not in folder_path):
            desktop_path = os.path.join(os.path.expanduser('~'), 'Desktop')
            folder_path = os.path.join(desktop_path, folder_path or 'New_Folder')
        
        # Expand user path if needed
        folder_path = os.path.expanduser(folder_path)
        
        if os.path.exists(folder_path):
            return f"Folder '{os.path.basename(folder_path)}' already exists."
        
        os.makedirs(folder_path, exist_ok=True)
        return f"Created folder '{os.path.basename(folder_path)}' on desktop."
    except Exception as e:
        return f"Error: {str(e)}"


def create_file(file_path, content=""):
    """Create a new file with content"""
    try:
        # If no path specified, create on desktop
        if not file_path or ('\\' not in file_path and '/' not in file_path):
            desktop_path = os.path.join(os.path.expanduser('~'), 'Desktop')
            file_path = os.path.join(desktop_path, file_path or 'new_file.txt')
        
        # Expand user path if needed
        file_path = os.path.expanduser(file_path)
        
        # Ensure directory exists
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        if os.path.exists(file_path):
            return f"File '{os.path.basename(file_path)}' already exists."
        
        with open(file_path, 'w') as f:
            f.write(content)
        return f"Created file '{os.path.basename(file_path)}'."
    except Exception as e:
        return f"Error: {str(e)}"


def read_file(file_path):
    """Read content from a file"""
    try:
        if not os.path.exists(file_path):
            return f"File '{file_path}' not found."
        with open(file_path, 'r') as f:
            content = f.read()[:200]
        return f"Content: {content}{'...' if len(content) == 200 else ''}"
    except Exception as e:
        return f"Error: {str(e)}"


def list_files(directory_path="."):
    """List files in a directory"""
    try:
        if not os.path.isdir(directory_path):
            return f"'{directory_path}' not found."
        files = os.listdir(directory_path)[:10]
        if not files:
            return "Directory is empty."
        return f"Files: {', '.join(files)}"
    except Exception as e:
        return f"Error: {str(e)}"


def open_application(app_name):
    """Open a desktop application"""
    try:
        app_name_lower = app_name.lower().strip()
        # Remove trailing punctuation that may have been captured from user input
        app_name_lower = app_name_lower.rstrip('.,!?;:')
        app_name = app_name.rstrip('.,!?;:')
        
        # Apps that should open as websites instead of desktop apps
        web_apps = {
            "linkedin": "https://www.linkedin.com",
            "twitter": "https://www.twitter.com", 
            "facebook": "https://www.facebook.com",
            "instagram": "https://www.instagram.com",
            "reddit": "https://www.reddit.com",
            "youtube": "https://www.youtube.com",
            "gmail": "https://mail.google.com",
            "google drive": "https://drive.google.com",
            "amazon": "https://www.amazon.com",
            "netflix": "https://www.netflix.com"
        }
        
        # Check if this should be opened as a website
        if app_name_lower in web_apps:
            webbrowser.open(web_apps[app_name_lower])
            print(f"[DEBUG] Opened {app_name} in browser: {web_apps[app_name_lower]}")
            return f"Successfully opened {app_name} in browser."
        
        if sys.platform == "win32":
            print(f"[DEBUG] Attempting to open {app_name_lower}...")

            # Desktop applications mapping for system apps (try these first)
            app_map = {
                # Basic Windows apps
                "calculator": "calc",
                "calc": "calc",
                "notepad": "notepad",
                "paint": "mspaint",
                "wordpad": "wordpad",
                "cmd": "cmd",
                "command prompt": "cmd",
                "powershell": "powershell",
                "task manager": "taskmgr",
                "taskmgr": "taskmgr",
                "control panel": "control",
                "settings": "ms-settings:",
                "file explorer": "explorer",
                "explorer": "explorer",
                
                # Browsers
                "chrome": "chrome",
                "google chrome": "chrome",
                "firefox": "firefox",
                "edge": "msedge",
                "microsoft edge": "msedge",
                "opera": "opera",
                "brave": "brave",
                "brave browser": "brave",
                "brick browser": "brave",
                "bravebrowser": "brave",
                
                # Media apps
                "vlc": "vlc",
                "spotify": "spotify",
                "itunes": "itunes",
                "windows media player": "wmplayer",
                
                # Office apps
                "word": "winword",
                "microsoft word": "winword",
                "excel": "excel",
                "microsoft excel": "excel",
                "powerpoint": "powerpnt",
                "microsoft powerpoint": "powerpnt",
                "outlook": "outlook",
                "microsoft outlook": "outlook",
                
                # Development tools
                "visual studio code": "code",
                "vscode": "code",
                "vs code": "code",
                "visual studio": "devenv",
                "notepad++": "notepad++",
                "sublime text": "sublime_text",
                
                # Other common apps
                "photoshop": "photoshop",
                "adobe photoshop": "photoshop",
                "steam": "steam",
                "epic games": "epicgameslauncher",
                "origin": "origin",
            }
            # Try mapped command for system apps first (more reliable for built-ins)
            if app_name_lower in app_map:
                command = app_map[app_name_lower]
                try:
                    subprocess.Popen(f'start "" "{command}"', shell=True)
                    print(f"[DEBUG] Launched mapped application: {app_name} -> {command}")
                    return f"Successfully opened {app_name}."
                except Exception as e:
                    print(f"[DEBUG] Error launching mapped app {command}: {e}")

            # Next, query PowerShell for matching Microsoft Store / UWP packages and launch explicitly
            try:
                ps_query = (
                    f"Get-AppxPackage | Where-Object {{ $_.Name -like '*{app_name_lower}*' }} | "
                    "Select-Object PackageFamilyName, Name | ConvertTo-Json -Depth 3"
                )
                probe = subprocess.run(['powershell', '-NoProfile', '-Command', ps_query], capture_output=True, text=True, timeout=8)
                if probe.returncode != 0:
                    print(f"[DEBUG] PowerShell probe returned code {probe.returncode}; stderr: {probe.stderr}")
                else:
                    stdout = probe.stdout.strip()
                    if not stdout:
                        print(f"[DEBUG] PowerShell probe found no packages for '{app_name_lower}'")
                    else:
                        # Parse JSON output from PowerShell
                        try:
                            packages = json.loads(stdout)
                        except Exception:
                            # If single object, try to parse manually
                            try:
                                packages = json.loads(stdout.replace("\r\n", "\n"))
                            except Exception as e:
                                print(f"[DEBUG] Failed to parse PowerShell JSON: {e}; raw: {stdout}")
                                packages = None

                        if packages:
                            # Normalize to list
                            if isinstance(packages, dict):
                                packages = [packages]

                            for pkg in packages:
                                pfn = pkg.get('PackageFamilyName') or pkg.get('packageFamilyName')
                                name = pkg.get('Name') or pkg.get('name')
                                print(f"[DEBUG] Found UWP package match: Name={name}, PFN={pfn}")
                                if pfn:
                                    launch_cmd = f"Start-Process 'shell:appsFolder\\{pfn}!App'"
                                    launch = subprocess.run(['powershell', '-NoProfile', '-Command', launch_cmd], capture_output=True, text=True, timeout=6)
                                    if launch.returncode == 0:
                                        print(f"[DEBUG] Launched UWP app {name} (PFN={pfn})")
                                        time.sleep(1)
                                        return f"Successfully opened {app_name}."
                                    else:
                                        print(f"[DEBUG] Failed to launch PFN={pfn}; rc={launch.returncode}; stderr={launch.stderr}")
                        else:
                            print(f"[DEBUG] No packages parsed for '{app_name_lower}'")
            except Exception as e:
                print(f"[DEBUG] Microsoft Store method failed: {e}")

            # Final fallback: only attempt direct Windows start for explicit paths or .exe files
            if ('\\' in app_name) or ('/' in app_name) or app_name_lower.endswith('.exe') or '.' in app_name:
                try:
                    subprocess.Popen(f'start "" "{app_name}"', shell=True)
                    print(f"[DEBUG] Launched via direct start: {app_name}")
                    return f"Successfully opened {app_name}."
                except Exception as e:
                    print(f"[DEBUG] Direct start failed: {e}")

            # Avoid triggering Windows 'cannot find file' popups by default
            return f"Could not find or open '{app_name}'. I tried app mappings and the Microsoft Store. If this is a desktop .exe, provide the full path or try a mapped name like 'open calculator'."
                
        else:
            # For non-Windows systems
            subprocess.Popen([app_name_lower])
            print(f"[DEBUG] Successfully opened application: {app_name}")
            return f"Successfully opened {app_name}."
            
    except Exception as e:
        return f"Error opening {app_name}: {str(e)}"


def open_website(url):
    """Open a website in default browser"""
    try:
        # Handle common website shortcuts
        website_shortcuts = {
            "google": "https://www.google.com",
            "youtube": "https://www.youtube.com",
            "facebook": "https://www.facebook.com",
            "twitter": "https://www.twitter.com",
            "instagram": "https://www.instagram.com",
            "linkedin": "https://www.linkedin.com",
            "github": "https://www.github.com",
            "stackoverflow": "https://stackoverflow.com",
            "reddit": "https://www.reddit.com",
            "amazon": "https://www.amazon.com",
            "netflix": "https://www.netflix.com",
            "gmail": "https://mail.google.com",
            "whatsapp web": "https://web.whatsapp.com",
        }
        
        url_lower = url.lower().strip()
        
        # Check if it's a shortcut
        if url_lower in website_shortcuts:
            final_url = website_shortcuts[url_lower]
        elif not url.startswith(('http://', 'https://')):
            final_url = 'https://' + url
        else:
            final_url = url
            
        webbrowser.open(final_url)
        return f"Opened {final_url}."
    except Exception as e:
        return f"Error opening website: {str(e)}"


def execute_code(code):
    """Execute Python code safely"""
    try:
        # Create a restricted environment
        allowed_modules = ['math', 'random', 'datetime', 'json']
        restricted_globals = {'__builtins__': {}}
        
        # Add safe built-ins
        safe_builtins = ['print', 'len', 'str', 'int', 'float', 'list', 'dict', 'range', 'sum', 'min', 'max']
        for builtin in safe_builtins:
            restricted_globals['__builtins__'][builtin] = __builtins__[builtin]
        
        # Execute code and capture output
        import io
        from contextlib import redirect_stdout
        
        output = io.StringIO()
        with redirect_stdout(output):
            exec(code, restricted_globals)
        
        result = output.getvalue()
        return f"Code executed successfully. Output: {result}" if result else "Code executed successfully."
    except Exception as e:
        return f"Error executing code: {str(e)}"


def process_function_call(function_name, arguments):
    """Process function calls from AI"""
    try:
        # File operations
        if function_name == "create_folder":
            return create_folder(arguments.get("folder_path"))
        elif function_name == "create_file":
            return create_file(arguments.get("file_path"), arguments.get("content", ""))
        elif function_name == "read_file":
            return read_file(arguments.get("file_path"))
        elif function_name == "list_files":
            return list_files(arguments.get("directory_path", "."))
        elif function_name == "delete_file":
            return delete_file(arguments.get("file_path"))
        elif function_name == "copy_file":
            return copy_file(arguments.get("source"), arguments.get("destination"))
        elif function_name == "move_file":
            return move_file(arguments.get("source"), arguments.get("destination"))
        elif function_name == "search_files":
            return search_files(arguments.get("query"), arguments.get("location"))
        elif function_name == "open_folder":
            return open_folder(arguments.get("folder_path"))
        
        # Application operations
        elif function_name == "open_application":
            return open_application(arguments.get("application_name"))
        elif function_name == "close_application":
            return close_application(arguments.get("application_name"))
        elif function_name == "list_running_apps":
            return list_running_apps()
        
        # Web operations
        elif function_name == "open_website":
            return open_website(arguments.get("url"))
        
        # System operations
        elif function_name == "get_system_info":
            return get_system_info()
        elif function_name == "run_command":
            return run_command(arguments.get("command"))
        elif function_name == "lock_computer":
            return lock_computer()
        elif function_name == "shutdown_computer":
            return shutdown_computer(arguments.get("delay", 60))
        elif function_name == "restart_computer":
            return restart_computer(arguments.get("delay", 60))
        
        # Screen operations
        elif function_name == "take_screenshot":
            return take_screenshot(arguments.get("filename", "screenshot.png"))
        elif function_name == "click_screen":
            return click_screen(arguments.get("x"), arguments.get("y"))
        elif function_name == "type_text":
            return type_text(arguments.get("text"))
        elif function_name == "press_key":
            return press_key(arguments.get("key"))
        
        # Window operations
        elif function_name == "minimize_all_windows":
            return minimize_all_windows()
        elif function_name == "maximize_window":
            return maximize_window()
        elif function_name == "switch_window":
            return switch_window()
        
        # Browser tab operations
        elif function_name == "close_tab":
            return close_tab()
        elif function_name == "close_browser":
            return close_browser()
        elif function_name == "close_current_window":
            return close_current_window()
        elif function_name == "new_tab":
            return new_tab()
        elif function_name == "refresh_page":
            return refresh_page()
        
        # YouTube controls
        elif function_name == "youtube_search_and_play":
            return youtube_search_and_play(arguments.get("query", ""))
        elif function_name == "youtube_click_first_video":
            return youtube_click_first_video()
        elif function_name == "youtube_pause_play":
            return youtube_pause_play()
        elif function_name == "youtube_volume_up":
            return youtube_volume_up()
        elif function_name == "youtube_volume_down":
            return youtube_volume_down()
        elif function_name == "youtube_next_video":
            return youtube_next_video()
        elif function_name == "youtube_previous_video":
            return youtube_previous_video()
        elif function_name == "youtube_fullscreen":
            return youtube_fullscreen()
        
        # Google controls
        elif function_name == "google_search":
            return google_search(arguments.get("query", ""))
        elif function_name == "google_search_direct":
            return google_search_direct(arguments.get("query", ""))
        
        # Facebook controls
        elif function_name == "facebook_post":
            return facebook_post(arguments.get("message", ""))
        
        # Notepad controls
        elif function_name == "notepad_write_text":
            return notepad_write_text(arguments.get("text", ""))
        elif function_name == "notepad_save_file":
            return notepad_save_file(arguments.get("filename", "document.txt"))
        
        # Calculator controls
        elif function_name == "calculator_calculate":
            return calculator_calculate(arguments.get("expression", ""))
        
        # Chrome controls
        elif function_name == "chrome_new_tab":
            return chrome_new_tab()
        elif function_name == "chrome_go_to_url":
            return chrome_go_to_url(arguments.get("url", ""))
        elif function_name == "chrome_refresh":
            return chrome_refresh()
        elif function_name == "chrome_back":
            return chrome_back()
        elif function_name == "chrome_forward":
            return chrome_forward()
        
        # Spotify controls
        elif function_name == "spotify_play_pause":
            return spotify_play_pause()
        elif function_name == "spotify_next_track":
            return spotify_next_track()
        elif function_name == "spotify_previous_track":
            return spotify_previous_track()
        
        # Calculator
        elif function_name == "calculator_calculate":
            return calculator_calculate(arguments.get("expression", ""))
        
        # Code execution
        elif function_name == "execute_code":
            return execute_code(arguments.get("code"))
        
        else:
            return f"Unknown function: {function_name}"
    except Exception as e:
        return f"Error processing function call: {str(e)}"


def main():
    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("❌ GROQ_API_KEY not found in .env file!")

    client = Groq(api_key=api_key)

    print("✅ Groq Jarvis Online Mode Enabled")
    
    # Test TTS on startup
    print("🔊 Testing voice synthesis...")
    speak_text("Jarvis is ready to assist you.")
    print("✅ Voice synthesis working")

    recorder = AudioToTextRecorder(
        model="tiny.en",
        language="en",
        spinner=False
    )

    # Comprehensive system prompt for full desktop control
    system_prompt = """You are Jarvis, Kousik's advanced desktop AI with DEEP APP CONTROL. Give short responses or use functions.
    
    GOOGLE SEARCH COMMANDS:
    - "Search [query] on Google" → FUNCTION_CALL: google_search({"query": "search term"})
    - "Google search [query]" → FUNCTION_CALL: google_search({"query": "search term"})
    - "Search on Google [query]" → FUNCTION_CALL: google_search({"query": "search term"})
    - "Google [query]" → FUNCTION_CALL: google_search({"query": "search term"})
    
    YOUTUBE CONTROLS:
    - "Play [song] on YouTube" → FUNCTION_CALL: youtube_search_and_play({"query": "song name"})
    - "Click first video" → FUNCTION_CALL: youtube_click_first_video({})
    - "Pause YouTube" → FUNCTION_CALL: youtube_pause_play({})
    - "YouTube volume up" → FUNCTION_CALL: youtube_volume_up({})
    - "Next video" → FUNCTION_CALL: youtube_next_video({})
    
    CHROME CONTROLS:
    - "Open new tab" → FUNCTION_CALL: chrome_new_tab({})
    - "Go to [website]" → FUNCTION_CALL: chrome_go_to_url({"url": "website.com"})
    - "Refresh page" → FUNCTION_CALL: chrome_refresh({})
    - "Go back" → FUNCTION_CALL: chrome_back({})
    
    CLOSE COMMANDS:
    - "Close tab" → FUNCTION_CALL: close_tab({})
    - "Close YouTube" → FUNCTION_CALL: close_tab({})
    - "Close browser" → FUNCTION_CALL: close_browser({})
    
    OTHER APPS:
    - "Write [text] in notepad" → FUNCTION_CALL: notepad_write_text({"text": "content"})
    - "Calculate [expression]" → FUNCTION_CALL: calculator_calculate({"expression": "4 plus 5"})
    - "Post [message] on Facebook" → FUNCTION_CALL: facebook_post({"message": "text"})
    
    BASIC CONTROLS:
    - "Open YouTube" → FUNCTION_CALL: open_website({"url": "youtube.com"})
    - "Open WhatsApp" → FUNCTION_CALL: open_application({"application_name": "whatsapp"})
    - "Open [website]" → FUNCTION_CALL: open_website({"url": "website.com"})
    - "Open [app]" → FUNCTION_CALL: open_application({"application_name": "app"})
    
    CONVERSATION:
    - "Hey Jarvis" → "Hello! Ready to help."
    - "What is my name?" → "Your name is Kousik."
    - For knowledge questions like "Who is [person]?", give direct answers without using functions.
    
    CRITICAL: Only use the exact function names listed above. Never create new function names.
    """
    
    conversation_history = []

    while True:
        print("\nYou: ", end="", flush=True)

        user_input = recorder.text()
        print(user_input)

        # ✅ EXIT WORKS ALWAYS
        if "exit" in user_input.lower() or "quit" in user_input.lower() or "bye" in user_input.lower():
            goodbye_msg = "Shutting down... Goodbye Kousik"
            print(f"\nJarvis: {goodbye_msg} 👋\n")
            speak_text(goodbye_msg)
            recorder.shutdown()
            os._exit(0)   # ✅ Force stop everything


        # Add to conversation history
        conversation_history.append({"role": "user", "content": user_input})
        
        # Keep only last 10 messages to manage context
        if len(conversation_history) > 10:
            conversation_history = conversation_history[-10:]

        try:
            # Create messages with history
            messages = [
                {"role": "system", "content": system_prompt}
            ] + conversation_history
            
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=messages,
                max_tokens=150,  # Limit response length
                temperature=0.7,
                stream=False
            )

            jarvis_response = response.choices[0].message.content
            
            # Check if response contains function call
            if "FUNCTION_CALL:" in jarvis_response:
                lines = jarvis_response.split('\n')
                function_result = ""
                clean_lines = []
                
                for line in lines:
                    if line.strip().startswith("FUNCTION_CALL:"):
                        try:
                            # Parse and execute function
                            func_part = line.split("FUNCTION_CALL:", 1)[1].strip()
                            func_name = func_part.split('(')[0].strip()
                            args_str = func_part[func_part.find('(')+1:func_part.rfind(')')]
                            
                            # Fix JSON format - replace single quotes with double quotes
                            args_str = args_str.replace("'", '"')
                            
                            print(f"🔧 {func_name}")
                            
                            # Parse JSON arguments
                            if args_str.strip():
                                args = json.loads(args_str)
                            else:
                                args = {}
                            
                            # Execute the function
                            function_result = process_function_call(func_name, args)
                            
                        except json.JSONDecodeError as e:
                            # Fallback: try to extract arguments manually
                            try:
                                if 'application_name' in args_str:
                                    app_name = args_str.split(':')[1].strip().strip('"\'')
                                    args = {'application_name': app_name}
                                    function_result = process_function_call(func_name, args)
                                elif 'url' in args_str:
                                    url = args_str.split(':')[1].strip().strip('"\'')
                                    args = {'url': url}
                                    function_result = process_function_call(func_name, args)
                                else:
                                    function_result = process_function_call(func_name, {})
                            except:
                                function_result = f"Could not parse arguments for {func_name}"
                        except Exception as e:
                            function_result = f"Error: {str(e)}"
                    else:
                        clean_lines.append(line)
                
                # Format clean output
                if function_result:
                    if "Opened" in function_result or "Closed" in function_result or "Created" in function_result:
                        final_response = f"✅ {function_result}"
                    elif "Error" in function_result or "Unknown function" in function_result:
                        final_response = f"❌ {function_result}"
                    else:
                        final_response = function_result
                else:
                    final_response = "Task completed."
            
            # Handle "Search X on YouTube" specifically
            elif "search" in user_input.lower() and "on youtube" in user_input.lower():
                # Extract search query
                query = user_input.lower().replace("search", "").replace("on youtube", "").strip()
                function_result = youtube_search_and_play(query)
                final_response = f"✅ {function_result}"
            
            # Handle "Search X on Google" specifically
            elif "search" in user_input.lower() and "on google" in user_input.lower():
                # Extract search query
                query = user_input.lower().replace("search", "").replace("on google", "").strip()
                function_result = google_search(query)
                final_response = f"✅ {function_result}"
            
            # Handle "Search X" (without specifying platform - default to YouTube)
            elif "search" in user_input.lower() and "youtube" not in user_input.lower() and "google" not in user_input.lower():
                # Extract search query
                query = user_input.lower().replace("search", "").strip()
                print(f"[DEBUG] 'Search' command without platform specified, defaulting to YouTube")
                function_result = youtube_search_and_play(query)
                final_response = f"✅ {function_result}"
            
            # Handle "Close YouTube" specifically  
            elif "close youtube" in user_input.lower():
                function_result = close_browser()
                final_response = f"✅ {function_result}"
            
            # Handle "Close [app]" for any application
            elif "close " in user_input.lower():
                app_name = user_input.lower().replace("close", "").strip()
                function_result = close_application(app_name)
                final_response = f"✅ {function_result}"
            
            # Handle malformed function calls (wrong format)
            elif any(keyword in jarvis_response.upper() for keyword in ["LIST_RUNNING_APPS:", "OPEN_APPLICATION:", "CLOSE_APPLICATION:"]):
                # Extract and fix malformed function calls
                if "LIST_RUNNING_APPS:" in jarvis_response:
                    function_result = list_running_apps()
                    final_response = f"✅ {function_result}"
                else:
                    final_response = "Please rephrase your request."
            
            # Handle "Open [app]" specifically for any app
            elif "open " in user_input.lower():
                app_name = user_input.lower().replace("open", "").strip()
                if app_name in ["youtube"]:
                    function_result = open_website("youtube.com")
                    final_response = f"✅ {function_result}"
                elif app_name in ["google"]:
                    function_result = open_website("google.com")
                    final_response = f"✅ {function_result}"
                else:
                    function_result = open_application(app_name)
                    final_response = f"✅ {function_result}"
            
            # Removed automatic action triggers based on assistant text to avoid false positives.
            # Actions are now triggered from explicit user_input patterns only.
            
            else:
                # Handle conversational responses - check user input first
                if "who is" in user_input.lower() or "who's" in user_input.lower():
                    # Let AI provide the actual answer
                    final_response = jarvis_response.strip()[:150] if jarvis_response.strip() else "I don't have information about that person."
                elif any(word in user_input.lower() for word in ["what is", "what's", "define", "explain", "tell me about"]):
                    # Let AI provide the actual answer
                    final_response = jarvis_response.strip()[:150] if jarvis_response.strip() else "I can search that for you on Google."
                elif any(greeting in jarvis_response.lower() for greeting in ["hello", "hi", "hey", "greetings"]):
                    final_response = "Hello! Ready to help."
                elif "what are you doing" in user_input.lower():
                    final_response = "Ready for commands."
                elif "how are you" in user_input.lower():
                    final_response = "All systems operational."
                elif "what is my name" in user_input.lower():
                    final_response = "Your name is Kousik."
                elif "thank you" in user_input.lower() or "thanks" in user_input.lower():
                    final_response = "You're welcome!"
                elif "what can you do" in user_input.lower() or "what you can do" in user_input.lower():
                    final_response = "I control apps, files, browser tabs, calculator, and system."
                elif "capabilities" in user_input.lower() or "help" in user_input.lower():
                    final_response = "I open/close apps, manage files, control browser, calculate math."
                elif len(jarvis_response.strip()) > 50:  # If response is too long
                    final_response = "How can I help you?"
                else:
                    final_response = jarvis_response.strip()[:50]  # Use AI response but limit length
            
            # Add AI response to history
            conversation_history.append({"role": "assistant", "content": final_response})
            
            print(f"Jarvis: {final_response}\n")
            speak_text(final_response)
        except Exception as e:
            print("\n❌ Error:", e)


if __name__ == "__main__":
    main()

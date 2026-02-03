# JARVIS AI - Voice-Controlled Desktop Automation

A comprehensive voice-controlled AI assistant built with Python that provides full desktop automation capabilities using Groq API and RealtimeSTT.

## 🚀 Features

### 🎤 Voice Recognition & Speech
- **Real-time voice recognition** using RealtimeSTT
- **Text-to-speech responses** with pyttsx3
- **Conversational AI** powered by Groq API (Llama 3.1)
- **Natural language processing** for command interpretation

### 🌐 Web Browser Control
- **Google Search**: "Search [query] on Google"
- **YouTube Control**: 
  - Search and play videos: "Play [song] on YouTube"
  - Pause/resume: "Pause YouTube"
  - Volume control: "YouTube volume up/down"
  - Next/previous video navigation
  - Fullscreen toggle
- **Website Navigation**:
  - Open any website: "Open [website]"
  - New tab creation: "Open new tab"
  - Page refresh, back/forward navigation
  - Tab and browser closing

### 📱 Application Management
- **Open Applications**: "Open [app name]"
  - Supports: Calculator, Notepad, Paint, Chrome, Firefox, WhatsApp, Telegram, Discord, Spotify, VLC, Word, Excel, PowerPoint, VS Code, and more
- **Close Applications**: "Close [app name]"
- **List Running Apps**: View all currently running applications
- **Process Management**: Terminate specific processes

### 📁 File & Folder Operations
- **Create Files**: Create new files with optional content
- **Create Folders**: Create new directories
- **File Search**: Search for files by name across the system
- **File Management**: Copy, move, delete files and folders
- **Folder Navigation**: Open folders in File Explorer
- **Directory Listing**: List contents of directories

### 🖥️ System Control
- **Window Management**:
  - Minimize all windows
  - Maximize current window
  - Switch between windows
- **System Operations**:
  - Lock computer
  - Shutdown with delay
  - Restart with delay
  - System information (CPU, RAM, Disk usage)
- **Screenshots**: Take and save screenshots

### 🎮 GUI Automation
- **Screen Interaction**: Click at specific coordinates
- **Text Input**: Type text automatically
- **Key Presses**: Send keyboard shortcuts and key combinations
- **Mouse Control**: Automated clicking and navigation

### 🧮 Built-in Tools
- **Calculator**: Perform mathematical calculations
- **Notepad Integration**: Write and save text files
- **Command Execution**: Run system commands
- **Code Execution**: Execute Python code safely

### 🎵 Media Control
- **Spotify Control**: Play/pause, next/previous track
- **Volume Control**: System volume adjustment
- **Video Control**: Pause/resume videos

## 🛠️ Installation

### Prerequisites
```bash
pip install groq
pip install RealtimeSTT
pip install pyttsx3
pip install pyautogui
pip install psutil
pip install python-dotenv
pip install requests
```

### Setup
1. Clone or download the project
2. Create a `.env` file in the project directory
3. Add your Groq API key:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```
4. Run the application:
   ```bash
   python voice_groq.py
   ```

## 🎯 Usage Examples

### Voice Commands

**Web & Search:**
- "Search React JS on Google"
- "Open YouTube"
- "Play music on YouTube"
- "Close tab"

**Applications:**
- "Open WhatsApp"
- "Open Calculator"
- "Close Chrome"
- "List running apps"

**File Operations:**
- "Create folder MyProject"
- "Create file test.txt"
- "Search files python"
- "Open folder Documents"

**System Control:**
- "Take screenshot"
- "Lock computer"
- "Get system info"
- "Minimize all windows"

**Calculations:**
- "Calculate 25 plus 30"
- "What is 15 times 8"

**Conversational:**
- "Hey Jarvis"
- "What is my name?"
- "What can you do?"
- "Thank you"

## 🔧 Technical Details

### Architecture
- **AI Model**: Llama 3.1 8B Instant via Groq API
- **Voice Recognition**: RealtimeSTT with Whisper tiny.en model
- **Text-to-Speech**: pyttsx3 engine
- **GUI Automation**: pyautogui for screen control
- **Process Management**: psutil for system monitoring

### Key Components
- **Function Call System**: Robust JSON parsing with fallback methods
- **Error Handling**: Comprehensive exception handling and debug logging
- **Response Processing**: Smart detection of AI responses vs function calls
- **Conversation History**: Context-aware conversations with memory
- **Cross-Platform**: Windows-optimized with cross-platform compatibility

### Security Features
- **Safe Code Execution**: Restricted Python environment for code execution
- **Process Isolation**: Secure application and process management
- **Input Validation**: Sanitized user inputs and commands

## 🎨 Customization

### Adding New Applications
Edit the `app_map` dictionary in `open_application()` function to add new applications.

### Modifying Voice Commands
Update the `system_prompt` to add new command patterns and responses.

### Extending Functionality
Add new functions to `process_function_call()` to extend capabilities.

## 🐛 Troubleshooting

### Common Issues
- **Voice not recognized**: Check microphone permissions and settings
- **TTS not working**: Verify pyttsx3 installation and audio drivers
- **Apps not opening**: Ensure applications are installed and accessible
- **GUI automation fails**: Check screen resolution and coordinate settings

### Debug Mode
The application includes comprehensive debug logging. Check console output for detailed execution information.

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 📞 Support

For support and questions, please open an issue in the project repository.

---

**Built with ❤️ by Kousik Maity**

*Jarvis AI - Your Personal Desktop Automation Assistant*
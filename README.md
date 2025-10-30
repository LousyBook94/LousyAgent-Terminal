# 🔹 LousyAgent Terminal 🔹

<div align="center">

![Terminal Preview](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.7%2B-blue?style=for-the-badge)
![Rich](https://img.shields.io/badge/UI-Rich%20Library-purple?style=for-the-badge)

**🎨 A beautifully crafted terminal application that brings colorful elegance to your command-line experience! 🚀**

</div>

---

## ✨ **Features That Will Blow Your Mind**

<div align="left">

🌈 **Stunning Visual Design**
- Rich, colorful panels with elegant borders
- Beautiful welcome badges and goodbye messages
- Platform-aware styling (cyan for Windows, green for Linux/macOS)

🔄 **Smart Resize Handling**  
- Automatically adjusts layout when you resize your terminal
- Maintains perfect formatting across all screen sizes
- No more broken layouts when resizing!

⚡ **Powerful Command Execution**
- Execute any system command with beautiful output display
- Syntax-highlighted results (now with clean rendering!)
- Error handling with user-friendly messages

🎯 **User Experience Excellence**
- Clean, intuitive prompts
- Keyboard interrupt handling
- Graceful exit with farewell messages

</div>

---

## 🚀 **Get Started in 30 Seconds**

### Prerequisites
```bash
# Make sure you have Python 3.7+
python --version

# Install the Rich library (the magic behind the beauty!)
pip install rich
```

### Run the Magic ✨
```bash
python main.py
```

**That's it! You're now running the most beautiful terminal experience ever! 🎊**

---

## 📁 **Project Architecture**

```
🔧 LousyAgent Terminal Structure
│
├── 📄 main.py                    # 🚀 Your entry point to awesomeness
├── 📁 lousyagent/               # 💎 The main package
│   ├── __init__.py              # Package initialization & exports
│   ├── command_executor.py      # ⚡ Command execution engine  
│   ├── prompt.py               # 🎨 Beautiful prompt styling
│   ├── terminal.py             # 🏗️ Main terminal logic
│   ├── ui.py                   # 🎭 Rich UI components & panels
│   └── utils.py                # 🛠️ Utility functions
└── 📄 README.md                 # 📖 This beautiful documentation
```

---

## 🎯 **How It Works**

### **Core Components**

🏗️ **LousyAgentTerminal** (`terminal.py`)
- The main orchestrator that brings everything together
- Manages the terminal loop and user interaction
- Coordinates between all components seamlessly

⚡ **CommandExecutor** (`command_executor.py`)  
- Executes system commands with cross-platform support
- Handles Windows PowerShell, cmd, and Unix shells
- Smart error handling and timeout management

🎨 **UI** (`ui.py`)
- Creates those gorgeous visual panels you see
- Manages resize events and layout adjustments
- Stores panel data for seamless redraws

🎭 **Prompt System** (`prompt.py`)
- Platform-specific prompt styling
- Automatic color adaptation based on your OS

---

## 💻 **Usage Examples**

Once you're running the terminal, try these:

```bash
# Basic commands
dir                    # Windows directory listing
ls                     # Unix/Linux directory listing
python --version       # Check Python version

# Clear the screen (beautifully!)
clear                  # Unix/Linux
cls                    # Windows

# Exit gracefully
exit
quit

# Try some system commands
date                   # Show current date/time
whoami                 # Current user info
pwd                    # Print working directory
```

---

## 🎨 **Visual Showcase**

<div align="center">

### 🏆 **Welcome Experience**
```
╔══════════════════════════════════════════════════════╗
║                                                      ║
║  🔹 LOUSYAGENT TERMINAL 🔹                          ║
║                                                      ║  
╚══════ Platform: Windows | Type 'exit' to close ══════╝
```

### 📊 **Command Output Display**
```
╔═══════════════════════════════════════ ➤ dir ═════════════════════════════════════════════════╗
║                                                                                                    ║
║  Volume in drive C has no label.                                                                  ║
║  Directory of C:\Users\LousyBook01\Documents\Github\LousyAgent-Terminal                            ║
║                                                                                                    ║
║  10/30/2025  08:28 PM    <DIR>          .                                                          ║
║  10/30/2025  08:24 PM             1,188 main.py                                                   ║
║                                                                                                    ║
╚══════════════════════════════════════════════════════════════════════════════════════════════════╝
```

### 👋 **Graceful Exit**
```
╔════════════════════════════════════════════════════════════════════════════════════════════════╗
║                                                                                                ║
║  Thanks for using LousyAgent Terminal! 🚀                                                     ║
║                                                                                                ║
╚════════════════════════════════════════════════════════════════════════════════════════════════╝
```

</div>

---

## 🔧 **Troubleshooting**

### 🐛 **Common Issues & Solutions**

**Import Error? Missing Rich Library?** 
```bash
pip install rich
```

**Terminal not showing colors?**
- Make sure your terminal supports ANSI color codes
- Try running in a modern terminal (Windows Terminal, iTerm2, etc.)

**Resize issues?**
- The terminal should automatically handle resizing
- If you see layout issues, just restart the application

---

## 🎨 **Customization Ideas**

Want to make it even more awesome? Here are some ideas:

🎨 **Change Color Schemes**
- Edit `prompt.py` for different prompt colors
- Modify `ui.py` for custom panel styles

📝 **Add More Commands** 
- Extend `command_executor.py` with custom commands
- Add new UI panels in `ui.py`

🚀 **Performance Improvements**
- Optimize resize monitoring intervals
- Add command history features

---

## 🤝 **Contributing**

This is your playground! Feel free to:
- 🎨 Enhance the visual design
- ⚡ Add new features  
- 🐛 Fix bugs and improve stability
- 📖 Improve documentation

**Every contribution makes this terminal even more amazing! 🌟**

---

<div align="center">

### 🎊 **Ready to Experience Terminal Magic?**

**Just run:** `python main.py`

**And let the beauty begin!** ✨🚀💫

---

⭐ **Star this repo if you love beautiful terminals!** ⭐

**Made with ❤️ for developers who deserve better command-line experiences**

</div>
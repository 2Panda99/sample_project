# Python VS Code Debugging Guide

This project demonstrates how to run and debug Python files in VS Code.

## 🚀 Running Python Files

### Method 1: Using the Terminal
- Open VS Code: `code .`
- Open a Python file
- Press `Ctrl+`` to open the integrated terminal
- Run: `python3 filename.py`

### Method 2: Using Tasks (Keyboard Shortcuts)
- **Ctrl+F5**: Run current Python file without debugging
- **F5**: Start debugging the current file
- **Ctrl+Shift+P** → "Tasks: Run Task" → "Run Python File"

### Method 3: Using the Run Button
- Click the ▶️ button in the top-right corner of the editor
- Or right-click in the editor → "Run Python File in Terminal"

## 🐛 Debugging Python Files

### Setting Breakpoints
1. **F9**: Toggle breakpoint on current line
2. **Click** on the left margin (line numbers area)
3. Red dots indicate active breakpoints

### Starting Debug Session
1. **F5**: Start debugging
2. **Ctrl+Shift+D**: Open Debug view
3. Select "Python: Current File" configuration
4. Click the green ▶️ play button

### Debug Controls
- **F5**: Continue/Start debugging
- **Shift+F5**: Stop debugging
- **Ctrl+Shift+F5**: Restart debugging
- **F10**: Step Over (next line)
- **F11**: Step Into (enter function)
- **Shift+F11**: Step Out (exit function)
- **Ctrl+F10**: Run to cursor

### Debug Views
- **Variables**: See all variables and their values
- **Watch**: Add expressions to monitor
- **Call Stack**: See function call hierarchy
- **Breakpoints**: Manage all breakpoints

## 📁 Sample Files

### `main.py`
Basic example with functions, type hints, and docstrings.

### `debug_example.py`
Advanced debugging examples including:
- Recursive functions (factorial)
- Data processing with breakpoints
- Exception handling
- Loop debugging
- Variable inspection

## 🛠️ Debug Configurations

The `.vscode/launch.json` file contains several debug configurations:

1. **Python: Current File** - Debug the currently open file
2. **Python: Current File (External Terminal)** - Debug in external terminal
3. **Python: Module** - Debug a Python module
4. **Python: Attach** - Attach to running Python process
5. **Python: Django** - Debug Django applications
6. **Python: Flask** - Debug Flask applications

## 💡 Tips for Effective Debugging

1. **Use Conditional Breakpoints**: Right-click on breakpoint → "Edit Breakpoint"
2. **Inspect Variables**: Hover over variables or check the Variables panel
3. **Use the Debug Console**: Execute Python expressions during debugging
4. **Watch Expressions**: Add variables/expressions to the Watch panel
5. **Exception Breakpoints**: Break when exceptions are raised

## 🔧 Troubleshooting

### Python Interpreter Not Found
- Press `Ctrl+Shift+P` → "Python: Select Interpreter"
- Choose `/usr/bin/python3`

### Debugger Not Working
- Ensure the Python extension is installed
- Check that `debugpy` is available in your Python environment
- Restart VS Code if needed

### Breakpoints Not Hitting
- Ensure you're running in debug mode (F5), not just running (Ctrl+F5)
- Check that the file is saved
- Verify the correct Python interpreter is selected

## 🎯 Quick Start

1. Open `debug_example.py`
2. Set a breakpoint on line 15 (inside `calculate_factorial`)
3. Press **F5** to start debugging
4. Use **F10** to step through the code
5. Check the Variables panel to see values change
6. Press **F5** to continue execution

Happy debugging! 🐛✨

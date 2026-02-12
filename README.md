# Arduino Copy/Paste Button

A simple Arduino + Python project that lets you control copy, paste, and basic text selection using physical buttons.

This project connects an Arduino to your computer over serial. When a button is pressed, the Arduino sends a message, and a Python script listens and triggers the corresponding keyboard shortcut using PyAutoGUI.

---

## Features

- Copy and paste using physical buttons  
- Terminal mode toggle (Ctrl+Shift shortcuts for terminals)  
- Select all shortcut  
- Select left / right (Shift + arrow keys)  
- Auto-repeat support when holding buttons  
- Serial communication between Arduino and Python  

---

## How It Works

1. Arduino detects button presses.  
2. It sends simple messages over serial such as copy, paste, or terminal on.  
3. Python listens to the serial port.  
4. Python executes keyboard shortcuts using PyAutoGUI.  

---

## Hardware Requirements

- Arduino (Uno, Nano, etc.)  
- Push buttons  
- Optional LED for terminal mode indicator  
- Jumper wires  
- Breadboard (optional)  

---

## Software Requirements

- Python 3  
- pyserial  
- pyautogui  

Install Python dependencies with:

```
pip install pyserial pyautogui
```

---

## Setup

### 1. Upload Arduino Code

Upload the [Arduino sketch](/arduino/main/main.ino) to your board.

---

### 2. Run Python Script

Run:
```
python3 main.py
```
in the [Python folder](/python/).

Select your Arduino serial port when prompted.

Keep the terminal window open while using the macro buttons.

---

## Terminal Mode

Terminal mode changes shortcuts to use Ctrl+Shift instead of normal Ctrl shortcuts.

Example:
- Normal Copy → Ctrl + C  
- Terminal Copy → Ctrl + Shift + C  

An LED indicates whether terminal mode is active.

---

## Project Structure

arduino-copy-paste-btn/

```
│  
├── arduino/  
│   └── main 
│       └── main.ino  
├── python/  
│   └── main.py  
├── README.md  
└── LICENSE  
```

---

## License

MIT License – feel free to modify and expand this project.

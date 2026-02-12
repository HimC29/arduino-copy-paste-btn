import serial
import serial.tools.list_ports
import time
import pyautogui
from threading import Thread
from collections import deque

# Optimize pyautogui for speed
pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0  # Remove default pause between actions

# Command queue for processing
command_queue = deque()
processing_thread = None
running = True

def process_commands():
    """Process commands in a separate thread to avoid blocking serial reads"""
    global running
    while running:
        if command_queue:
            command = command_queue.popleft()
            try:
                if command == "copy":
                    if terminal_mode:
                        pyautogui.hotkey("ctrl", "shift", "c")
                    else:
                        pyautogui.hotkey("ctrl", "c")
                    print("\nCopied text!")

                elif command == "paste":
                    if terminal_mode:
                        pyautogui.hotkey("ctrl", "shift", "v")
                    else:
                        pyautogui.hotkey("ctrl", "v")
                    print("\nPasted text!")

                elif command == "select all":
                    if not terminal_mode:
                        pyautogui.hotkey("ctrl", "a")
                elif command == "select r":
                    if not terminal_mode:
                        pyautogui.hotkey("shift", "right")
                elif command == "select l":
                    if not terminal_mode:
                        pyautogui.hotkey("shift", "left")
            except Exception as e:
                print(f"Error processing command {command}: {e}")
        else:
            time.sleep(0.001)  # Small sleep to prevent CPU overload

def select_arduino_port():
    # Lists available serial ports and prompts the user to select one.
    # Get a list of available ports
    available_ports = [
        p for p in serial.tools.list_ports.comports()
        if p.description and p.description.lower() != "n/a"
    ]
    
    if not available_ports:
        print("No serial ports found.")
        return None

    print("Available serial ports:")
    # Display ports with an index number
    for i, port in enumerate(available_ports):
        # Using port.device for a reliable identifier
        print(f"{i + 1}: {port.device} - {port.description}")

    while True:
        try:
            # Prompt user for input
            choice = input("Port number: ")

            # Convert input to integer index
            port_index = int(choice) - 1

            # Validate the choice
            if 0 <= port_index < len(available_ports):
                selected_port = available_ports[port_index].device
                print(f"Selected port: {selected_port}")
                return selected_port
            else:
                print("Invalid input.")
        
        except ValueError:
            # Handle non-integer input
            print("Invalid input.")

def set_arduino(data):
    global arduino
    arduino = data

def read_data():
    # Reads a line of data from Arduino.
    try:
        if arduino.in_waiting > 0:
            # Read all available data to clear buffer
            data = arduino.read(arduino.in_waiting).decode('utf-8').strip()
            # Split by newlines and return the last complete command
            if data:
                lines = data.split('\n')
                return lines[-1] if lines[-1] else None
        return None
    except Exception as e:
        print("\nERROR: Could not recieve information from Arduino")
        print(f"Details: {e}")
        exit()

def main():
    global terminal_mode, processing_thread, running
    print("== Copy Paste Buttons - Arduino ==")

    port = select_arduino_port()
    if(port == None): exit()
    try:
        set_arduino(serial.Serial(port=port, baudrate=115200, timeout=.01))
    except Exception as e:
        print("\nERROR: Could not connect to Arduino")
        print(f"Details: {e}")
        exit()

    print("\nConnecting to Arduino...")
    time.sleep(2)
    print("Success!")
    
    # Start command processing thread
    terminal_mode = False
    processing_thread = Thread(target=process_commands, daemon=True)
    processing_thread.start()
    
    while True:
        readings = read_data()
        if(readings == None):
            continue

        elif(readings == "terminal on"):
            terminal_mode = True
        elif(readings == "terminal off"):
            terminal_mode = False
        else:
            # Queue all other commands for processing
            command_queue.append(readings)

if(__name__ == "__main__"):
    try:
        main()
    except KeyboardInterrupt:
        print()
        exit()
    except Exception as e:
        print(f"ERROR: {e}")
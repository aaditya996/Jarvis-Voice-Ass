# system_control.py
import os
import pyautogui
import time
import screen_brightness_control as sbc

import subprocess

def toggle_wifi(state="on"):
    try:
        wifi_name = "Wi-Fi"
        if state == "on":
            result = subprocess.run(
                ["netsh", "interface", "set", "interface", wifi_name, "admin=enable"],
                capture_output=True, text=True, shell=True
            )
        elif state == "off":
            result = subprocess.run(
                ["netsh", "interface", "set", "interface", wifi_name, "admin=disable"],
                capture_output=True, text=True, shell=True
            )

        # Debug output
        print("STDOUT:", result.stdout)
        print("STDERR:", result.stderr)

    except Exception as e:
        print("WiFi error:", e)

def open_bluetooth_settings():
    try:
        os.system("start ms-settings:bluetooth")
        return "Opening Bluetooth settings."
    except Exception as e:
        return f"Error: {str(e)}"

# 🔹 Volume control
def volume_control(action):
    if action == "up":
        pyautogui.press("volumeup")
    elif action == "down":
        pyautogui.press("volumedown")
    elif action == "mute":
        pyautogui.press("volumemute")

# 🔹 Shutdown / Restart / Lock
def system_control(action):
    if action == "shutdown":
        os.system("shutdown /s /t 1")
    elif action == "restart":
        os.system("shutdown /r /t 1")
    elif action == "lock":
        os.system("rundll32.exe user32.dll,LockWorkStation")

# 🔹 Brightness set
def set_brightness(level):
    try:
        sbc.set_brightness(level)
    except Exception as e:
        print("Brightness error:", e)

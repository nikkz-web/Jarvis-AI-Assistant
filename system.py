from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
import psutil
import screen_brightness_control as sbc
import os

def shutdown_pc():
    os.system("shutdown /s /t 5")
    return "Shutting down the computer."

def restart_pc():
    os.system("shutdown /r /t 5")
    return "Restarting the computer."

def lock_pc():
    os.system("rundll32.exe user32.dll,LockWorkStation")
    return "Locking the computer."

def set_brightness(level):
    try:
        level = max(0, min(100, int(level)))
        sbc.set_brightness(level)
        return f"Brightness set to {level}%"
    except Exception as e:
        return f"Brightness Error: {e}"

def set_volume(percent):
    devices = AudioUtilities.GetSpeakers()

    interface = devices.Activate(
        IAudioEndpointVolume._iid_,
        CLSCTX_ALL,
        None
    )

    volume = cast(interface, POINTER(IAudioEndpointVolume))

    level = max(0, min(100, percent))

    volume.SetMasterVolumeLevelScalar(level / 100, None)

    return f"Volume set to {level}%"


def battery():
    b = psutil.sensors_battery()
    if b:
        return f"Battery is {b.percent}%"
    return "Battery information not available."

def cpu():
    return f"CPU Usage: {psutil.cpu_percent()}%"

def ram():
    return f"RAM Usage: {psutil.virtual_memory().percent}%"
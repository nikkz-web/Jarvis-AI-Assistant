import pyautogui

def play_pause():
    pyautogui.press("playpause")
    return "Music toggled."

def next_song():
    pyautogui.press("nexttrack")
    return "Next song."

def previous_song():
    pyautogui.press("prevtrack")
    return "Previous song."
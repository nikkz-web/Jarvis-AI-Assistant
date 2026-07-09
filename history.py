import os
import datetime

FOLDER = "history"

if not os.path.exists(FOLDER):
    os.makedirs(FOLDER)


def save_history(sender, message):
    filename = datetime.datetime.now().strftime("%Y-%m-%d") + ".txt"
    path = os.path.join(FOLDER, filename)

    with open(path, "a", encoding="utf-8") as file:
        file.write(f"{sender}: {message}\n")
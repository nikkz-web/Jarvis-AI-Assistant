import urllib.parse

import webbrowser
import urllib.parse
import os

def search_web(query):
    url = "https://www.google.com/search?q=" + urllib.parse.quote(query)
    webbrowser.open(url)
    return f"Searching the web for {query}"



def open_website(site):
    import webbrowser

    site = site.lower().strip()

    websites = {
        "github": "https://github.com",
        "chatgpt": "https://chat.openai.com",
        "stackoverflow": "https://stackoverflow.com",
        "reddit": "https://reddit.com",
        "facebook": "https://facebook.com",
        "instagram": "https://instagram.com",
        "gmail": "https://mail.google.com",
        "linkedin": "https://linkedin.com",
        "x": "https://x.com",
        "twitter": "https://x.com"
    }

    if site in websites:
        webbrowser.open(websites[site])
        return f"Opening {site}"

    return "Website not found."


def open_folder(folder):
    folder = folder.lower().strip()

    folders = {
        "desktop": os.path.join(os.path.expanduser("~"), "Desktop"),
        "downloads": os.path.join(os.path.expanduser("~"), "Downloads"),
        "documents": os.path.join(os.path.expanduser("~"), "Documents"),
        "pictures": os.path.join(os.path.expanduser("~"), "Pictures"),
        "photos": os.path.join(os.getcwd(), "photos"),
        "screenshots": os.path.join(os.getcwd(), "screenshots")
    }

    if folder in folders:
        path = folders[folder]

        if os.path.exists(path):
            os.startfile(path)
            return f"Opening {folder} folder"
        else:
            return f"{folder} folder not found."

    return "Unknown folder."


def open_google():
    webbrowser.open("https://www.google.com")


def open_youtube():
    webbrowser.open("https://www.youtube.com")


def play_song(song):
    query = urllib.parse.quote(song)
    webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
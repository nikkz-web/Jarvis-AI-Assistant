import customtkinter as ctk
from PIL import Image
from commands import execute
from listen import listen
from history import save_history

import psutil
import time
import threading
import pystray


# ---------------- Theme ----------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ---------------- Window ----------------

app = ctk.CTk()
app.title("🤖 AVA AI Assistant v1.0")
app.geometry("950x650")
app.resizable(True, True)

try:
    app.iconbitmap("assets/jarvis.ico")
except:
    pass


# ---------------- System Tray ----------------

def show_window(icon, item):
    icon.stop()
    app.after(0, app.deiconify)

def quit_app(icon, item):
    icon.stop()
    app.after(0, app.destroy)

def hide_window():
    app.withdraw()

    image = Image.open("assets/Jarvis logo.png")

    menu = pystray.Menu(
        pystray.MenuItem("Open AVA", show_window),
        pystray.MenuItem("Exit", quit_app)
    )

    icon = pystray.Icon("AVA", image, "AVA AI Assistant", menu)
    icon.run()

def on_closing():
    threading.Thread(target=hide_window, daemon=True).start()

app.protocol("WM_DELETE_WINDOW", on_closing)

# ---------------- Logo ----------------

logo = ctk.CTkImage(
    light_image=Image.open("assets/Jarvis logo.png"),
    dark_image=Image.open("assets/Jarvis logo.png"),
    size=(100, 100)
)

logo_label = ctk.CTkLabel(
    app,
    image=logo,
    text=""
)
logo_label.pack(pady=(15, 5))

# ---------------- Title ----------------

title = ctk.CTkLabel(
    app,
    text="AVA AI ASSISTANT",
    font=("Segoe UI", 30, "bold")
)

title.pack()

version = ctk.CTkLabel(
    app,
    text="Version 1.0",
    font=("Segoe UI", 13)
)

version.pack()

status = ctk.CTkLabel(
    app,
    text="🟢 Status : Ready",
    font=("Segoe UI", 15, "bold"),
    text_color="#00FF88"
)

status.pack(pady=10)

chat = ctk.CTkTextbox(
    app,
    width=860,
    height=320,
    font=("Consolas", 15),
    corner_radius=15
)

chat.pack(
    padx=20,
    pady=10,
    fill="both",
    expand=True
)

chat.insert(
    "end",
    "══════════════════════════════════════\n"
    "🤖  AVA AI ASSISTANT v1.0\n"
    "══════════════════════════════════════\n\n"
    "Welcome Nikita!\n"
    "✅ System Online\n"
    "🚀 All modules loaded successfully.\n\n"
    "How can I help you today?\n\n"
)

chat.configure(state="disabled")

input_frame = ctk.CTkFrame(
    app,
    fg_color="transparent"
)

input_frame.pack(
    fill="x",
    padx=20,
    pady=10
)

entry = ctk.CTkEntry(
    input_frame,
    width=560,
    height=42,
    placeholder_text="Type your command..."
)

entry.grid(
    row=0,
    column=0,
    padx=8,
    sticky="ew"
)

input_frame.grid_columnconfigure(0, weight=1)


# ---------------- Chat Functions ----------------

def add_message(sender, message):
    chat.configure(state="normal")

    chat.tag_config("user", foreground="#66CCFF")
    chat.tag_config("jarvis", foreground="#00FF99")

    if "You" in sender:
        chat.insert("end", "\n👤 You\n", "user")
    else:
        chat.insert("end", "\n🤖 Jarvis\n", "jarvis")

    for char in str(message):
        chat.insert("end", char)
        chat.see("end")
        app.update()
        time.sleep(0.02)

    chat.insert("end", "\n\n")
    chat.configure(state="disabled")
typing_label = None


def show_typing():
    global typing_label

    if typing_label is None:
        typing_label = ctk.CTkLabel(
            app,
            text="🤖 Axon is typing...",
            font=("Segoe UI", 15),
            text_color="#00BFFF"
        )
        typing_label.pack(pady=(0, 5))

    dots = ""

    for _ in range(6):
        dots += "."
        typing_label.configure(text=f"🤖  is typing{dots}")
        app.update()
        time.sleep(0.3)


def clear_chat():
    chat.configure(state="normal")
    chat.delete("1.0", "end")
    chat.insert(
        "end",
        "══════════════════════════════════════\n"
        "🤖  Axon AI ASSISTANT v1.0\n"
        "══════════════════════════════════════\n\n"
        "Welcome Nikita!\n"
        "✅ System Online\n"
        "🚀 All modules loaded successfully.\n\n"
        "How can I help you today?\n\n"
    )
    chat.configure(state="disabled")


def set_status(mode):
    if mode == "ready":
        status.configure(
            text="🟢 Status : Ready",
            text_color="#00FF88"
        )

    elif mode == "listening":
        status.configure(
            text="🎤 Status : Listening",
            text_color="#00BFFF"
        )

    elif mode == "thinking":
        status.configure(
            text="🟡 Status : Thinking",
            text_color="#FFD700"
        )

    elif mode == "error":
        status.configure(
            text="🔴 Status : Error",
            text_color="#FF5555"
        )


# ---------------- Send ----------------

def send():
    command = entry.get().strip()

    if command == "":
        return

    add_message("👤 You", command)

    set_status("thinking")
    app.update()
    show_typing()

    try:
        reply = execute(command)

        typing_label.pack_forget()
        if reply == "EXIT":
            app.destroy()
            return

        if reply:
            add_message("🤖 Jarvis", reply)
        if reply == "EXIT":
            app.after(1000, app.destroy)

    except Exception as e:
        set_status("error")
        add_message("Error", str(e))
        app.after(2000, lambda: set_status("ready"))

    set_status("ready")

    entry.delete(0, "end")
    save_history("You", command)

    if reply:
        save_history("Jarvis", reply)


# ---------------- Voice ----------------

def voice():
    set_status("listening")
    app.update()

    command = listen()

    set_status("ready")

    if command:
        entry.delete(0, "end")
        entry.insert(0, command)
        send()


send_btn = ctk.CTkButton(
    input_frame,
    text="📤 Send",
    width=100,
    height=40,
    corner_radius=10,
    font=("Segoe UI", 14, "bold"),
    command=send
)
send_btn.grid(row=0, column=1, padx=5)

voice_btn = ctk.CTkButton(
    input_frame,
    text="🎤 Speak",
    width=100,
    height=40,
    corner_radius=10,
    font=("Segoe UI", 14, "bold"),
    command=voice
)
voice_btn.grid(row=0, column=2, padx=5)

clear_btn = ctk.CTkButton(
    input_frame,
    text="🗑 Clear",
    width=100,
    height=40,
    corner_radius=10,
    font=("Segoe UI", 14, "bold"),
    command=clear_chat
)
clear_btn.grid(row=0, column=3, padx=5)

entry.bind("<Return>", lambda event: send())

# ---------------- System Info ----------------

battery_label = ctk.CTkLabel(
    app,
    text="🔋 Battery: --%"
)
battery_label.pack()

cpu_label = ctk.CTkLabel(
    app,
    text="⚙️ CPU: --%"
)
cpu_label.pack()

ram_label = ctk.CTkLabel(
    app,
    text="🧠 RAM: --%"
)
ram_label.pack()

time_label = ctk.CTkLabel(
    app,
    text="🕒 --:--:--",
    font=("Segoe UI", 14, "bold")
)
time_label.pack(pady=5)

# ---------------- Footer ----------------

footer = ctk.CTkLabel(
    app,
    text="© 2026 AVA AI Assistant | Developed by Nikita Chauhan",
    font=("Segoe UI", 12)
)
footer.pack(side="bottom", pady=8)


# ---------------- Live Clock ----------------

def update_time():
    current = time.strftime("%I:%M:%S %p")
    time_label.configure(text=f"🕒 {current}")
    app.after(1000, update_time)


from wake_word import wait_for_wake_word
from speech import speak

def background_listener():
    while True:
        wait_for_wake_word()

        app.after(0, app.deiconify)
        app.after(0, app.lift)

        # Mic ko thoda time do release hone ka
        time.sleep(0.5)

        speak("Yes Nikita, I am listening.")

        # TTS khatam hone ke baad bhi thoda wait
        time.sleep(0.5)

        command = listen()

        if command:
            app.after(0, lambda: entry.delete(0, "end"))
            app.after(0, lambda: entry.insert(0, command))
            app.after(0, send)

# ---------------- Live System Monitor ----------------

def update_system():
    battery = psutil.sensors_battery()

    if battery:
        battery_label.configure(
            text=f"🔋 Battery: {battery.percent}%"
        )
    else:
        battery_label.configure(
            text="🔋 Battery: N/A"
        )

    cpu_label.configure(
        text=f"⚙️ CPU: {psutil.cpu_percent()}%"
    )

    ram_label.configure(
        text=f"🧠 RAM: {psutil.virtual_memory().percent}%"
    )

    app.after(2000, update_system)


# ---------------- Start ----------------

update_time()
update_system()
app.attributes("-alpha", 0.0)

def fade():
    alpha = app.attributes("-alpha")
    if alpha < 1:
        app.attributes("-alpha", alpha + 0.05)
        app.after(20, fade)

fade()
listener_thread = threading.Thread(
    target=background_listener,
    daemon=True
)
listener_thread.start()
entry.focus()
app.mainloop()

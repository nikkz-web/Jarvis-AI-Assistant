import pywhatkit
from contacts import contacts

def send_whatsapp(name, message):
    name = name.lower()

    if name not in contacts:
        return "Contact not found."

    number = contacts[name]

    pywhatkit.sendwhatmsg_instantly(
        number,
        message,
        wait_time=15,
        tab_close=True,
        close_time=3
    )

    return f"Message sent to {name}"
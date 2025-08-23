
from pynput import keyboard

word = ""

def on_press(key):
    global word
    try:
        word += key.char
    except AttributeError:
        if key == keyboard.Key.space or key == keyboard.Key.enter:
            if word:
                print(f"Word typed is {word}")
                word = ""


with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
 






from pynput import keyboard
from datetime import date
import json
import os
import threading
import time
from collections import Counter

today = str(date.today())
if os.path.exists(f"{today}.json"):
    with open(f"{today}.json", "r", encoding="utf-8" ) as file:
        all_words = json.load(file)
else:
    all_words = {today: []}
word = ""

def save():
    global word
    words = all_words[today]
    word_counts = Counter(words)

    sorted_words = [w for w, _ in word_counts.most_common()]
    all_words[today] = sorted_words
    
    with open(f"{today}.json", "w",  encoding="utf-8") as file:
        json.dump(all_words, file, indent=2, ensure_ascii=False)
    print(f"Saved {len(all_words[today])} words to {today}.json")

    top_words =word_counts.most_common(10)

    with open(f"{today}_most_common.txt", "w", encoding="utf-8") as txt_file:
         for word, count in top_words:
             txt_file.write(f"{word}: {count}\n")
             

def add_word():
    global word, all_words, today
    if not word:
        return
    if len(word) > 50:
        word = ""
        return
    if not any(c.isalpha() for c in word):
        word = ""
        return
    all_words[today].append(word)
    print(f"Word typed: {word}")
    word = ""

def on_press(key):
    global word, all_words, today
    word_ending_keys = [keyboard.Key.space, keyboard.Key.enter]
    try:
        word += key.char
    except AttributeError:
        if key in word_ending_keys:
            add_word()
            
        elif key == keyboard.Key.esc:
            add_word()
            save()
            return False
        
def auto_save():
    while True:
        time.sleep(300) 
        save()

def read_json():
    global all_words, today
    try:
        with open(f"{today}.json", "r",  encoding="utf-8") as file:
            json.load(file)
    except FileNotFoundError:
        all_words = {today: []}
        with open(f"{today}.json", "w", encoding="utf-8") as file:
            json.dump(all_words, file, indent=2, ensure_ascii=False)
        print(f"{today}.json did not exist. Created new file.")

        
    


autosave_thread = threading.Thread(target=auto_save, daemon = True)
autosave_thread.start()
read_json()



with keyboard.Listener(on_press=on_press) as listener:
        listener.join()


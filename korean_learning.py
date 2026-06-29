import tkinter as tk
from gtts import gTTS
import pygame
import threading
import os
import random
import time

words = [
    ("안녕하세요", "Hello"),
    ("감사합니다", "Thank You"),
    ("사랑해요", "I Love You"),
    ("네", "Yes"),
    ("아니요", "No"),
    ("안녕", "Hi")
]

pygame.mixer.init()

def play_audio(text):
    try:
        pygame.mixer.music.stop()

        filename = f"word_{int(time.time() * 1000)}.mp3"

        tts = gTTS(text=text, lang="ko")
        tts.save(filename)

        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()

    except Exception as e:
        print(e)

def next_word():
    korean, english = random.choice(words)

    korean_label.config(text=korean)
    english_label.config(text=english)

    threading.Thread(
        target=play_audio,
        args=(korean,),
        daemon=True
    ).start()

root = tk.Tk()
root.title("Korean Learning Assistant")
root.geometry("500x300")

title_label = tk.Label(
    root,
    text="Korean Learning Assistant",
    font=("Arial", 18)
)
title_label.pack(pady=15)

korean_label = tk.Label(
    root,
    text="",
    font=("Arial", 28)
)
korean_label.pack(pady=20)

english_label = tk.Label(
    root,
    text="",
    font=("Arial", 18)
)
english_label.pack(pady=10)

next_button = tk.Button(
    root,
    text="Next Word",
    font=("Arial", 14),
    command=next_word
)
next_button.pack(pady=20)

next_word()

root.mainloop()
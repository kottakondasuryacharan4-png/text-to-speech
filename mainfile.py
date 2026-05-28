import pyttsx3
import tkinter as tk
from tkinter import ttk

# Initialize engine
engine = pyttsx3.init()

def speak_text():
    text = text_box.get("1.0", tk.END)
    if text.strip() != "":
        engine.setProperty('rate', speed_slider.get())
        engine.setProperty('volume', volume_slider.get())
        
        selected_voice = voice_combo.get()
        voices = engine.getProperty('voices')
        
        for voice in voices:
            if selected_voice in voice.name:
                engine.setProperty('voice', voice.id)
                break
        
        engine.say(text)
        engine.runAndWait()

def stop_speaking():
    engine.stop()

# Create window
root = tk.Tk()
root.title("Text to Speech Reader")
root.geometry("500x400")

# Text box
text_box = tk.Text(root, height=10, width=50)
text_box.pack(pady=10)

# Voice selection
voices = engine.getProperty('voices')
voice_names = [voice.name for voice in voices]

voice_combo = ttk.Combobox(root, values=voice_names)
voice_combo.set(voice_names[0])
voice_combo.pack(pady=5)

# Speed control
tk.Label(root, text="Speed").pack()
speed_slider = tk.Scale(root, from_=100, to=300, orient=tk.HORIZONTAL)
speed_slider.set(150)
speed_slider.pack()

# Volume control
tk.Label(root, text="Volume").pack()
volume_slider = tk.Scale(root, from_=0, to=1, resolution=0.1, orient=tk.HORIZONTAL)
volume_slider.set(1)
volume_slider.pack()

# Buttons
speak_btn = tk.Button(root, text="Speak", command=speak_text, bg="green", fg="white")
speak_btn.pack(pady=5)

stop_btn = tk.Button(root, text="Stop", command=stop_speaking, bg="red", fg="white")
stop_btn.pack(pady=5)

# Run app
root.mainloop()
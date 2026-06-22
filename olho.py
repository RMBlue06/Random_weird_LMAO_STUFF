import tkinter as tk
from pynput import keyboard
import win32api
import time

class TheObserver:
    def __init__(self):
        # Janela
        self.root = tk.Tk()
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-transparentcolor", "white")
        self.root.configure(bg="white")
        
        # Elemento visual
        self.label = tk.Label(self.root, text="👁️", font=("Arial", 40), bg="white")
        self.label.pack(expand=True)
        
        self.last_activity = time.time()
        
        # Listeners e Loops
        self.listener = keyboard.Listener(on_press=self.reset_timer)
        self.listener.start()
        
        self.seguir_rato()
        self.update_state()
        
        self.root.mainloop()

    def reset_timer(self, key):
        self.last_activity = time.time()
        self.label.config(text="👁️")

    def seguir_rato(self):
        # Aqui usamos x, y = win32api.GetCursorPos() conforme corrigido
        x, y = win32api.GetCursorPos()
        self.root.geometry(f"100x100+{x + 20}+{y + 20}")
        self.root.after(30, self.seguir_rato)

    def update_state(self):
        if time.time() - self.last_activity > 5:
            self.label.config(text="😴")
        self.root.after(1000, self.update_state)

if __name__ == "__main__":
    TheObserver()
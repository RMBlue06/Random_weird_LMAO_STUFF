import tkinter as tk
import win32gui
import win32process
import time
from pynput import keyboard

class FocusBlur:
    def __init__(self):
        self.root = tk.Tk()
        self.root.attributes("-alpha", 0.3) # Opacidade inicial (0.0 a 1.0)
        self.root.attributes("-topmost", True)
        self.root.overrideredirect(True)
        self.root.configure(bg="gray")
        
        self.last_activity = time.time()
        self.listener = keyboard.Listener(on_press=self.reset_timer)
        self.listener.start()
        
        self.ajustar_ao_foco()
        self.root.mainloop()

    def reset_timer(self, key):
        self.last_activity = time.time()
        self.root.attributes("-alpha", 0.0) # Torna o filtro invisível ao escrever

    def ajustar_ao_foco(self):
        # Obtém a janela ativa
        hwnd = win32gui.GetForegroundWindow()
        rect = win32gui.GetWindowRect(hwnd)
        x, y, x2, y2 = rect
        
        # Ajusta o tamanho do filtro ao tamanho da janela ativa
        self.root.geometry(f"{x2-x}x{y2-y}+{x}+{y}")
        
        # Se inativo há mais de 10s, "embaça" (aumenta opacidade)
        if time.time() - self.last_activity > 10:
            self.root.attributes("-alpha", 0.6)
            
        self.root.after(100, self.ajustar_ao_foco)

if __name__ == "__main__":
    FocusBlur()
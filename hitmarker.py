import tkinter as tk
from pynput import keyboard
from threading import Thread
from PIL import Image, ImageTk
import os

class MLGOverlay:
    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw() 
        self.contagem = 0
        self.listener = keyboard.Listener(on_press=self.na_tecla_pressionada)
        self.listener.start()
        print("MLG Overlay Ativo! Escreve em qualquer lugar...")
        self.root.mainloop()

    def animar_gif(self, label, frames, frame_index):
        """Função recursiva para trocar os frames do GIF"""
        label.config(image=frames[frame_index])
        # Chama a si mesma para o próximo frame após 50ms (velocidade do GIF)
        next_frame = (frame_index + 1) % len(frames)
        label.after(50, lambda: self.animar_gif(label, frames, next_frame))

    def disparar_efeito(self, arquivo_img, tamanho):
        overlay = tk.Toplevel(self.root)
        overlay.overrideredirect(True)
        overlay.attributes("-topmost", True)
        overlay.attributes("-transparentcolor", "black")
        overlay.geometry(f"{tamanho}x{tamanho}+600+300")
        overlay.configure(bg="black")
        
        img = Image.open(arquivo_img)
        
        # Usamos getattr para evitar que o editor reclame sobre 'n_frames' ou 'is_animated'
        if getattr(img, "is_animated", False):
            frames = []
            try:
                # Obter número de frames de forma segura
                num_frames = getattr(img, "n_frames", 1)
                for i in range(num_frames):
                    img.seek(i)
                    frame = img.resize((tamanho, tamanho)).convert("RGBA")
                    frames.append(ImageTk.PhotoImage(frame))
            except EOFError:
                pass
            
            lbl = tk.Label(overlay, bg="black")
            lbl.pack(expand=True)
            self.animar_gif(lbl, frames, 0)
        else:
            photo = ImageTk.PhotoImage(img.resize((tamanho, tamanho)))
            lbl = tk.Label(overlay, image=photo, bg="black")
            setattr(lbl, 'image', photo)
            lbl.pack(expand=True)

        overlay.after(500, overlay.destroy)

    def na_tecla_pressionada(self, key):
        self.contagem += 1
        if self.contagem % 1000 == 0:
            Thread(target=self.disparar_efeito, args=(r"C:\Users\RFMarques\Desktop\Rfm_Apps\useless_stuff\especial.gif", 300)).start()
        elif self.contagem % 100 == 0:
            Thread(target=self.disparar_efeito, args=(r"C:\Users\RFMarques\Desktop\Rfm_Apps\useless_stuff\hitmarker.png", 150)).start()

if __name__ == "__main__":
    app = MLGOverlay()
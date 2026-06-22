import tkinter as tk
from screeninfo import get_monitors
import os
from PIL import Image, ImageTk, ImageSequence

class DVDAntiSleep:
    def __init__(self, root):
        self.root = root
        monitors = get_monitors()
        target_monitor = monitors[1] if len(monitors) > 1 else monitors[0]
        
        self.root.geometry(f"{target_monitor.width}x{target_monitor.height}+{target_monitor.x}+{target_monitor.y}")
        self.root.attributes('-topmost', True)
        self.root.overrideredirect(True)
        self.root.config(bg="#FF00FF")
        self.root.attributes('-transparentcolor', "#FF00FF")
        
        self.canvas = tk.Canvas(root, bg="#FF00FF", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        # Imagem base
        self.img_base = ImageTk.PhotoImage(Image.open(r"C:\Users\RFMarques\Desktop\Rfm_Apps\useless_stuff\R.png").resize((150, 150)))
        self.logo = self.canvas.create_image(100, 100, image=self.img_base)
        
        # Label para o GIF (escondido inicialmente)
        self.gif_label = tk.Label(root, bg="#FF00FF")
        
        self.dx, self.dy = 10, 10
        self.animate()

    def animate(self):
        self.canvas.move(self.logo, self.dx, self.dy)
        pos = self.canvas.bbox(self.logo)
        
        hit_h = (pos[0] <= 0 or pos[2] >= self.root.winfo_width())
        hit_v = (pos[1] <= 0 or pos[3] >= self.root.winfo_height())
        
        if hit_h: self.dx = -self.dx
        if hit_v: self.dy = -self.dy
            
        if hit_h and hit_v:
            self.show_gif(r"C:\Users\RFMarques\Desktop\Rfm_Apps\useless_stuff\9trlv5.gif")
            
        self.root.after(20, self.animate)

    def show_gif(self, gif_path):
        # Carrega o GIF e mostra-o no centro por 2 segundos
        gif = Image.open(gif_path)
        frames = [ImageTk.PhotoImage(frame.copy().resize((360, 202))) for frame in ImageSequence.Iterator(gif)]
        
        def update_frame(i):
            if i < len(frames):
                self.gif_label.config(image=frames[i])
                self.root.after(50, lambda: update_frame(i + 1))
            else:
                self.gif_label.place_forget() # Esconde quando acaba

        self.gif_label.place(relx=0.5, rely=0.5, anchor="center")
        update_frame(0)

root = tk.Tk()
app = DVDAntiSleep(root)
root.mainloop()
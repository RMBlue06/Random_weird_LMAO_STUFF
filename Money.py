import tkinter as tk
from tkinter import ttk
import requests
from PIL import Image, ImageTk
import os

class MLGConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("MLG GLOBAL CURRENCY CONVERTER")
        self.root.geometry("800x650")

        # Caminho da imagem
        caminho_img = os.path.join(os.path.dirname(__file__), "C:\\Users\\RFMarques\\Desktop\\Rfm_Apps\\useless_stuff\\31711_4-78398892-imgingest-2219672973910374493.png")
        
        # Carregar e aplicar o fundo
        self.bg_image = Image.open(caminho_img).resize((800, 650))
        self.bg_photo = ImageTk.PhotoImage(self.bg_image)
        self.canvas = tk.Canvas(root, width=800, height=650, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")

        # Elementos da UI
        self.canvas.create_text(400, 80, text="$$$ MLG MONEY $$$", font=("Impact", 45), fill="#39FF14")

        self.valor_entry = tk.Entry(root, font=("Courier", 20), justify="center")
        self.canvas.create_window(400, 190, window=self.valor_entry, width=250, height=40)

        self.moedas = ["EUR", "USD", "GBP", "JPY", "BRL"]
        
        self.origem = ttk.Combobox(root, values=self.moedas, font=("Courier", 15))
        self.origem.set("EUR")
        self.canvas.create_window(350, 275, window=self.origem, width=120)

        self.destino = ttk.Combobox(root, values=self.moedas, font=("Courier", 15))
        self.destino.set("USD")
        self.canvas.create_window(550, 275, window=self.destino, width=120)

        self.btn = tk.Button(root, text="CONVERTER 360º", font=("Impact", 20), 
                             bg="#39FF14", fg="black", command=self.converter)
        self.canvas.create_window(400, 360, window=self.btn, width=250, height=50)

        self.res_label = self.canvas.create_text(400, 480, text="RESULTADO: -", 
                                                 font=("Courier", 25, "bold"), fill="#39FF14")

    def converter(self):
        try:
            val = float(self.valor_entry.get())
            url = f"https://api.exchangerate-api.com/v4/latest/{self.origem.get()}"
            taxa = requests.get(url).json()['rates'][self.destino.get()]
            resultado = val * taxa
            self.canvas.itemconfig(self.res_label, text=f"RESULTADO: {resultado:.2f} {self.destino.get()}")
        except:
            self.canvas.itemconfig(self.res_label, text="ERRO: NOOB DETECTED")

if __name__ == "__main__":
    root = tk.Tk()
    app = MLGConverter(root)
    root.mainloop()
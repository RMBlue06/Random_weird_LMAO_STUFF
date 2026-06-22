import tkinter as tk
from tkinter import ttk
import requests
from PIL import Image, ImageTk
import os

class MLGConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Conversor MLG - Autocompletar")
        self.root.geometry("800x650")
        
        self.moedas_pt = { # Dicionário mantido como na versão anterior
            "AED": "Dirham dos Emirados Árabes Unidos", "AFN": "Afegani Afegão", "ALL": "Lek Albanês",

            "AMD": "Dram Arménio", "ANG": "Florim das Antilhas Holandesas", "AOA": "Kwanza Angolano",

            "ARS": "Peso Argentino", "AUD": "Dólar Australiano", "AWG": "Florim de Aruba",

            "AZN": "Manat Azeri", "BAM": "Marco Conversível da Bósnia", "BBD": "Dólar de Barbados",

            "BDT": "Taka do Bangladesh", "BGN": "Lev Búlgaro", "BHD": "Dinar Bareinita",

            "BIF": "Franco do Burundi", "BMD": "Dólar das Bermudas", "BND": "Dólar do Brunei",

            "BOB": "Boliviano", "BRL": "Real Brasileiro", "BSD": "Dólar das Bahamas",

            "BTN": "Ngultrum do Butão", "BWP": "Pula do Botswana", "BYN": "Rublo Bielorrusso",

            "BZD": "Dólar de Belize", "CAD": "Dólar Canadiano", "CDF": "Franco Congolês",

            "CHF": "Franco Suíço", "CLP": "Peso Chileno", "CNY": "Iuan Chinês",

            "COP": "Peso Colombiano", "CRC": "Colon da Costa Rica", "CUP": "Peso Cubano",

            "CVE": "Escudo de Cabo Verde", "CZK": "Coroa Checa", "DJF": "Franco do Djibouti",

            "DKK": "Coroa Dinamarquesa", "DOP": "Peso Dominicano", "DZD": "Dinar Argelino",

            "EGP": "Libra Egípcia", "ERN": "Nakfa da Eritreia", "ETB": "Birr Etíope",

            "EUR": "Euro", "FJD": "Dólar de Fiji", "FKP": "Libra das Ilhas Malvinas",

            "GBP": "Libra Esterlina", "GEL": "Lari Georgiano", "GHS": "Cedi do Gana",

            "GIP": "Libra de Gibraltar", "GMD": "Dalasi da Gâmbia", "GNF": "Franco da Guiné",

            "GTQ": "Quetzal da Guatemala", "GYD": "Dólar da Guiana", "HKD": "Dólar de Hong Kong",

            "HNL": "Lempira das Honduras", "HRK": "Kuna Croata", "HTG": "Gourde do Haiti",

            "HUF": "Forint Húngaro", "IDR": "Rupia Indonésia", "ILS": "Novo Shekel Israelita",

            "INR": "Rupia Indiana", "IQD": "Dinar Iraquiano", "IRR": "Rial Iraniano",

            "ISK": "Coroa Islandesa", "JMD": "Dólar Jamaicano", "JOD": "Dinar Jordaniano",

            "JPY": "Iene Japonês", "KES": "Xelim Queniano", "KGS": "Som do Quirguistão",

            "KHR": "Riel Cambojano", "KMF": "Franco das Comores", "KPW": "Won Norte-Coreano",

            "KRW": "Won Sul-Coreano", "KWD": "Dinar Kuwaitiano", "KYD": "Dólar das Ilhas Caimão",

            "KZT": "Tenge Cazaque", "LAK": "Kip do Laos", "LBP": "Libra Libanesa",

            "LKR": "Rupia do Sri Lanka", "LRD": "Dólar Liberiano", "LSL": "Loti do Lesoto",

            "LYD": "Dinar Líbio", "MAD": "Dirham Marroquino", "MDL": "Leu Moldavo",

            "MGA": "Ariary de Madagáscar", "MKD": "Denar Macedónio", "MMK": "Kyat de Myanmar",

            "MNT": "Tugrik Mongol", "MOP": "Pataca de Macau", "MRU": "Ouguiya da Mauritânia",

            "MUR": "Rupia Mauriciana", "MVR": "Rufiyaa das Maldivas", "MWK": "Kwacha do Malawi",

            "MXN": "Peso Mexicano", "MYR": "Ringgit Malaio", "MZN": "Metical de Moçambique",

            "NAD": "Dólar Namibiano", "NGN": "Naira Nigeriana", "NIO": "Córdoba Nicaraguense",

            "NOK": "Coroa Norueguesa", "NPR": "Rupia Nepalesa", "NZD": "Dólar Neo-Zelandês",

            "OMR": "Rial de Omã", "PAB": "Balboa Panamenho", "PEN": "Sol Peruano",

            "PGK": "Kina da Papua-Nova Guiné", "PHP": "Peso Filipino", "PKR": "Rupia Paquistanesa",

            "PLN": "Zloty Polaco", "PYG": "Guarani Paraguaio", "QAR": "Rial do Catar",

            "RON": "Leu Romeno", "RSD": "Dinar Sérvio", "RUB": "Rublo Russo",

            "RWF": "Franco Ruandês", "SAR": "Rial Saudita", "SBD": "Dólar das Ilhas Salomão",

            "SCR": "Rupia das Seicheles", "SDG": "Libra Sudanesa", "SEK": "Coroa Sueca",

            "SGD": "Dólar de Singapura", "SHP": "Libra de Santa Helena", "SLL": "Leone de Serra Leoa",

            "SOS": "Xelim Somali", "SRD": "Dólar do Suriname", "SYP": "Libra Síria",

            "SZL": "Lilangeni do Essuatíni", "THB": "Baht Tailandês", "TJS": "Somoni Tajique",

            "TMT": "Manat Turcomeno", "TND": "Dinar Tunisino", "TOP": "Pa'anga de Tonga",

            "TRY": "Lira Turca", "TTD": "Dólar de Trinidade e Tobago", "TWD": "Dólar de Taiwan",

            "TZS": "Xelim da Tanzânia", "UAH": "Hryvnia Ucraniano", "UGX": "Xelim Ugandês",

            "USD": "Dólar Americano", "UYU": "Peso Uruguaio", "UZS": "Som Uzbeque",

            "VND": "Dong Vietnamita", "VUV": "Vatu de Vanuatu", "WST": "Tala de Samoa",

            "XAF": "Franco CFA", "XCD": "Dólar das Caraíbas Orientais", "XDR": "Direitos de Saque Especiais",

            "XOF": "Franco CFA Ocidental", "XPF": "Franco CFP", "YER": "Rial Iemenita",

            "ZAR": "Rand Sul-Africano", "ZMW": "Kwacha da Zâmbia", "ZWL": "Dólar do Zimbabué"
        }

        # Carregar Fundo
        caminho_img = "null"
        if os.path.exists(caminho_img):
            self.bg_image = Image.open(caminho_img).resize((800, 650))
            self.bg_photo = ImageTk.PhotoImage(self.bg_image)
            self.canvas = tk.Canvas(root, width=800, height=650, highlightthickness=0)
            self.canvas.pack(fill="both", expand=True)
            self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")
        else:
            self.canvas = tk.Canvas(root, width=800, height=650, bg="black")
            self.canvas.pack(fill="both", expand=True)

        self.lista_completa = self.obter_lista_completa()

        # UI
        self.canvas.create_text(400, 80, text="$$$ MLG MONEY $$$", font=("Impact", 45), fill="#39FF14")
        self.valor_entry = tk.Entry(root, font=("Courier", 20), justify="center")
        self.canvas.create_window(400, 190, window=self.valor_entry, width=250, height=40)

        # Comboboxes com filtro
        self.origem = ttk.Combobox(root, values=self.lista_completa, font=("Courier", 10))
        self.origem.set("EUR - Euro")
        self.origem.bind('<KeyRelease>', lambda e: self.filtrar(e, self.origem))
        self.canvas.create_window(400, 275, window=self.origem, width=400)

        self.destino = ttk.Combobox(root, values=self.lista_completa, font=("Courier", 10))
        self.destino.set("USD - Dólar Americano")
        self.destino.bind('<KeyRelease>', lambda e: self.filtrar(e, self.destino))
        self.canvas.create_window(400, 320, window=self.destino, width=400)

        self.btn = tk.Button(root, text="CONVERTER 360º", font=("Impact", 20), bg="#39FF14", command=self.converter)
        self.canvas.create_window(400, 400, window=self.btn, width=250, height=50)

        self.res_label = self.canvas.create_text(400, 500, text="RESULTADO: -", font=("Courier", 20, "bold"), fill="#39FF14")

    def filtrar(self, event, combobox):
        """Filtra a lista do combobox com base no que o utilizador escreve"""
        valor_digitado = combobox.get().lower()
        if valor_digitado == "":
            combobox['values'] = self.lista_completa
        else:
            filtradas = [m for m in self.lista_completa if valor_digitado in m.lower()]
            combobox['values'] = filtradas
            combobox.event_generate('<Down>') # Abre a lista automaticamente

    def obter_lista_completa(self):
        # Aqui vais usar a lógica da lista que já tínhamos (completa)
        return sorted([f"{cod} - {self.moedas_pt.get(cod, 'Moeda ' + cod)}" for cod in self.moedas_pt.keys()])

    def converter(self):
        # Lógica de conversão permanece igual
        try:
            origem = self.origem.get().split(' - ')[0]
            destino = self.destino.get().split(' - ')[0]
            val = float(self.valor_entry.get().replace(',', '.'))
            url = f"https://api.exchangerate-api.com/v4/latest/{origem}"
            taxa = requests.get(url).json()['rates'][destino]
            self.canvas.itemconfig(self.res_label, text=f"RESULTADO: {val * taxa:.2f} {destino}")
        except:
            self.canvas.itemconfig(self.res_label, text="ERRO: NOOB DETECTED")

if __name__ == "__main__":
    root = tk.Tk()
    app = MLGConverter(root)
    root.mainloop()
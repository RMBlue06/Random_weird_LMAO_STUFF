import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pyautogui
import pygetwindow as gw
import pyperclip
import re
import time
import subprocess
from threading import Thread
from pathlib import Path
import openpyxl
from typing import Optional, Callable

class PyAutoGUIAutomationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("LASO Transportes Especiais - IP Automation")
        self.root.geometry("1120x990")
        self.root.configure(bg="#002B5B")
        
        self.csv_file_path: str | None = None
        self.ip_list_file_path: str | None = None
        self.ip_targets: list[str] = []
        self.running = False
        
        self.ip_var = tk.StringVar(value="192.168.100.135")
        self.username_var = tk.StringVar(value="Vodafone")
        self.password_var = tk.StringVar(value="Onenet")
        
        self.csv_label = None
        self.ip_list_label = None

        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.8

        self.setup_laso_ui()
        self.log("🚛 LASO Transportes Especiais - Sistema de Automação IP Inicializado")
        self.check_emergency_stop()

    def setup_laso_ui(self):
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TFrame", background="#002B5B")
        style.configure("TLabel", background="#002B5B", foreground="#FFFFFF")
        style.configure("Accent.TButton", font=("Segoe UI", 11, "bold"), padding=12, background="#C8102E")
        style.map("Accent.TButton", background=[('active', '#E31B2E')])

        main_frame = ttk.Frame(self.root, padding="25")
        main_frame.grid(row=0, column=0, sticky="nsew")

        # Header LASO
        header = tk.Frame(main_frame, bg="#002B5B")
        header.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0,20))
        tk.Label(header, text="LASO", font=("Segoe UI", 32, "bold"), fg="#C8102E", bg="#002B5B").pack(side=tk.LEFT)
        tk.Label(header, text="TRANSPORTES ESPECIAIS", font=("Segoe UI", 18, "bold"), fg="#FFFFFF", bg="#002B5B").pack(side=tk.LEFT, padx=15)

        tk.Label(main_frame, text="Sistema de Automação IP", font=("Segoe UI", 14), fg="#A0D8FF", bg="#002B5B").grid(row=1, column=0, columnspan=2, pady=(0,20))

        # Campos
        self.create_field(main_frame, "IP Único:", 2, self.ip_var)
        self.create_field(main_frame, "Lista de IPs:", 3, None, is_file=True, command=self.select_ip_list, label_var="ip_list_label")
        self.create_field(main_frame, "Utilizador:", 4, self.username_var)
        self.create_field(main_frame, "Password:", 5, self.password_var, is_password=True)
        self.create_field(main_frame, "Ficheiro CSV:", 6, None, is_file=True, command=self.select_csv, label_var="csv_label")

        # Instructions
        instr = tk.LabelFrame(main_frame, text=" INSTRUÇÕES ", fg="#C8102E", bg="#002B5B", font=("Segoe UI", 11, "bold"))
        instr.grid(row=7, column=0, columnspan=2, sticky="ew", pady=15)
        instr_text = tk.Text(instr, height=7, bg="#001F40", fg="#FFFFFF", font=("Consolas", 10))
        instr_text.pack(fill=tk.BOTH, expand=True, padx=12, pady=8)
        instr_text.insert(tk.END, """• Edge em Fullscreen (F11)
• Mantenha a janela visível
• Paragem de Emergência: Rato no canto superior esquerdo""")
        instr_text.config(state="disabled")

        # Log
        log_frame = tk.LabelFrame(main_frame, text=" LOG DE OPERAÇÕES ", fg="#C8102E", bg="#002B5B", font=("Segoe UI", 11, "bold"))
        log_frame.grid(row=8, column=0, columnspan=2, sticky="nsew", pady=10)
        self.log_text = tk.Text(log_frame, height=18, bg="#001F40", fg="#00FF9D", font=("Consolas", 10))
        self.log_text.pack(fill=tk.BOTH, expand=True, padx=12, pady=8)

        # Buttons
        btn_frame = ttk.Frame(main_frame)
        btn_frame.grid(row=9, column=0, columnspan=2, pady=20)
        self.start_btn = ttk.Button(btn_frame, text="▶ INICIAR AUTOMACÃO", style="Accent.TButton", command=self.start_automation)
        self.start_btn.pack(side=tk.LEFT, padx=10)
        self.stop_btn = ttk.Button(btn_frame, text="⛔ PARAR", command=self.stop_automation, state="disabled")
        self.stop_btn.pack(side=tk.LEFT, padx=10)

        self.status_var = tk.StringVar(value="PRONTO")
        tk.Label(main_frame, textvariable=self.status_var, font=("Segoe UI", 12, "bold"), fg="#FFD700", bg="#002B5B").grid(row=10, column=0, columnspan=2, pady=10)

        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(8, weight=1)

    def create_field(self, parent, text: str, row: int, var=None, is_file: bool = False, command: Optional[Callable] = None, is_password: bool = False, label_var: Optional[str] = None):
        ttk.Label(parent, text=text, font=("Segoe UI", 10)).grid(row=row, column=0, sticky="w", pady=8)
        frame = ttk.Frame(parent)
        frame.grid(row=row, column=1, sticky="ew", padx=10, pady=8)
        
        if is_file:
            lbl = ttk.Label(frame, text="Nenhum ficheiro selecionado", foreground="#CCCCCC")
            lbl.pack(side=tk.LEFT, fill=tk.X, expand=True)
            if command:
                ttk.Button(frame, text="PROCURAR", command=command).pack(side=tk.RIGHT)
            else:
                ttk.Button(frame, text="PROCURAR").pack(side=tk.RIGHT)
            if label_var:
                setattr(self, label_var, lbl)
        else:
            show_char = "*" if is_password else ""
            if var:
                ttk.Entry(frame, textvariable=var, show=show_char).pack(fill=tk.X, expand=True)
            else:
                ttk.Entry(frame, show=show_char).pack(fill=tk.X, expand=True)

    def log(self, message: str):
        if hasattr(self, 'log_text') and self.log_text:
            self.log_text.config(state="normal")
            self.log_text.insert(tk.END, f"[{time.strftime('%H:%M:%S')}] {message}\n")
            self.log_text.see(tk.END)
            self.log_text.config(state="disabled")
            self.root.update_idletasks()

    # ====================== FUNÇÕES DE AUTOMACÃO ======================

    def select_csv(self):
        path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv"), ("All files", "*.*")])
        if path and self.csv_label:
            self.csv_file_path = path
            self.csv_label.config(text=Path(path).name, foreground="#00FF9D")
            self.log(f"CSV selecionado: {Path(path).name}")

    def select_ip_list(self):
        path = filedialog.askopenfilename(filetypes=[("Excel/CSV/Text", "*.xlsx *.csv *.txt")])
        if path and self.ip_list_label:
            self.ip_list_file_path = path
            self.ip_list_label.config(text=Path(path).name, foreground="#00FF9D")
            self.log(f"Lista de IPs selecionada: {Path(path).name}")

    def read_ip_list(self) -> list[str]:
        if not self.ip_list_file_path:
            ip = self.ip_var.get().strip()
            return [ip] if ip else []
        path = Path(self.ip_list_file_path)
        text = ""
        try:
            if path.suffix.lower() == ".xlsx":
                wb = openpyxl.load_workbook(path, data_only=True)
                for sheet in wb:
                    for row in sheet.iter_rows(values_only=True):
                        text += " ".join(str(cell) for cell in row if cell) + "\n"
            elif path.suffix.lower() == ".csv":
                with open(path, newline="", encoding="utf-8-sig") as f:
                    text = f.read()
            else:
                text = path.read_text(encoding="utf-8-sig")
        except Exception as e:
            self.log(f"Erro ao ler IPs: {e}")
        return self.extract_ips_from_text(text)

    def extract_ips_from_text(self, text: str) -> list[str]:
        ips: list[str] = []
        seen = set()
        for match in re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", text):
            if match not in seen and all(0 <= int(x) <= 255 for x in match.split(".")):
                ips.append(match)
                seen.add(match)
        return ips

    def check_emergency_stop(self):
        if self.running:
            try:
                x, y = pyautogui.position()
                if x < 40 and y < 40:
                    self.log("🚨 PARAGEM DE EMERGÊNCIA")
                    self.stop_automation()
                    return
            except:
                pass
        self.root.after(400, self.check_emergency_stop)

    def activate_edge_window(self, ip=None):
        windows = [w for w in gw.getAllWindows() if "edge" in w.title.lower()]
        if ip:
            windows = [w for w in windows if ip in w.title]
        if windows:
            win = windows[0]
            win.activate()
            win.maximize()
            time.sleep(0.8)
            return True
        return False

    def ensure_fullscreen(self, ip):
        self.activate_edge_window(ip)
        time.sleep(1.2)

    def continue_through_ssl_warning(self, ip):
        self.ensure_fullscreen(ip)
        self.log("🔒 Tratando aviso de segurança...")
        time.sleep(2)
        w, h = pyautogui.size()
        pyautogui.click(int(w*0.22), int(h*0.68))
        time.sleep(1.5)
        for _ in range(8):
            pyautogui.scroll(-500)
            time.sleep(0.3)
        pyautogui.click(int(w*0.65), int(h*0.72))
        time.sleep(3)

    def click_directory_menu(self, ip):
        self.activate_edge_window(ip)
        self.log("🔍 Acedendo a Directory...")
        
        w, h = pyautogui.size()
        
        # Click on "Directory" in the left sidebar
        # Based on the screenshot, Directory is in the sidebar under "Operation"
        directory_x = int(w * 0.056250)
        directory_y = int(h * 0.411111)
        
        self.log("Clicando em Directory na barra lateral...")
        pyautogui.click(directory_x, directory_y)
        time.sleep(4)
        return True

    def import_directory_csv(self, ip):
        if not self.csv_file_path:
            self.log("❌ Nenhum CSV selecionado")
            return False

        self.activate_edge_window(ip)
        self.log("📤 A carregar CSV...")
        self.log(f"Ficheiro: {self.csv_file_path}")

        # Get Edge window for accurate coordinates
        edge_windows = [w for w in gw.getAllWindows() if "edge" in w.title.lower()]
        if not edge_windows:
            self.log("❌ Janela Edge não encontrada")
            return False
        
        window = edge_windows[0]
        
        # Scroll down to find the "Import Directory (CSV)" section
        self.log("Procurando secção de Import Directory...")
        for _ in range(8):
            pyautogui.scroll(-3)
            time.sleep(0.4)
        time.sleep(1)

        # Click "Choose File" button - based on window position
        self.log("Clicando em 'Choose File' para selecionar CSV...")
        choose_file_x = window.left + int(window.width * 0.379688)
        choose_file_y = window.top + int(window.height * 0.219444)
        pyautogui.click(choose_file_x, choose_file_y)
        time.sleep(2)

        # Handle file dialog - type the path directly
        self.log(f"Inserindo caminho do ficheiro: {self.csv_file_path}")
        pyperclip.copy(str(self.csv_file_path))
        time.sleep(0.3)
        pyautogui.hotkey("ctrl", "v")
        time.sleep(1)
        
        # Press Enter to confirm file selection
        self.log("Confirmando seleção do ficheiro...")
        pyautogui.press("enter")
        time.sleep(3)

        # Click LOAD button
        self.log("🔄 Clicando em LOAD...")
        load_x = window.left + int(window.width * 0.183333)
        load_y = window.top + int(window.height * 0.859259)
        pyautogui.click(load_x, load_y)
        time.sleep(4)

        # Wait for Import Preview page to load
        self.log("⏳ Aguardando pré-visualização...")
        time.sleep(3)

        # Click "on" for "Delete Directory before"
        self.log("☑️ Clicando em 'on' para Delete Directory before...")
        on_x = window.left + int(window.width * 0.278646)
        on_y = window.top + int(window.height * 0.441667)
        pyautogui.click(on_x, on_y)
        time.sleep(1)

        # Click "Save" button
        self.log("💾 Clicando em 'Save'...")
        save_x = window.left + int(window.width * 0.189062)
        save_y = window.top + int(window.height * 0.384259)
        pyautogui.click(save_x, save_y)
        time.sleep(5)

        self.log("✅ Ficheiro CSV carregado e guardado com sucesso!")
        return True

    def fill_browser_login_dialog(self, username, password):
        self.log("🔑 Inserindo credenciais...")
        pyautogui.typewrite(username, interval=0.06)
        time.sleep(0.5)
        pyautogui.press('tab')
        time.sleep(0.6)
        pyautogui.typewrite(password, interval=0.06)
        time.sleep(0.5)
        pyautogui.press('enter')
        time.sleep(7)

    def run_for_ip(self, ip, username, password, index, total):
        self.status_var.set(f"IP {index}/{total}")
        self.log(f"\n{'='*75}\n🚛 PROCESSANDO IP {index}/{total}: {ip}\n{'='*75}")

        try:
            subprocess.Popen([r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", "--new-window", f"https://{ip}"])
            time.sleep(5)

            self.continue_through_ssl_warning(ip)
            self.fill_browser_login_dialog(username, password)

            self.log("✅ Login concluído")
            if self.click_directory_menu(ip):
                time.sleep(2)
                self.import_directory_csv(ip)
                self.log(f"🎉 IP {ip} → CONCLUÍDO")
        except Exception as e:
            self.log(f"❌ Erro em {ip}: {e}")

    def start_automation(self):
        if not self.csv_file_path:
            messagebox.showerror("Erro", "Selecione um ficheiro CSV!")
            return

        try:
            self.ip_targets = self.read_ip_list()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao ler IPs:\n{e}")
            return

        if not self.ip_targets:
            messagebox.showerror("Erro", "Nenhum IP válido encontrado.")
            return

        if messagebox.askyesno("Confirmar", f"Iniciar automação para {len(self.ip_targets)} IP(s)?"):
            self.start_btn.config(state="disabled")
            self.stop_btn.config(state="normal")
            self.log_text.delete(1.0, tk.END)
            self.running = True
            Thread(target=self.run_automation, daemon=True).start()

    def run_automation(self):
        username = self.username_var.get()
        password = self.password_var.get()
        try:
            for i, ip in enumerate(self.ip_targets, 1):
                if not self.running: 
                    break
                self.run_for_ip(ip, username, password, i, len(self.ip_targets))
                if self.running and i < len(self.ip_targets):
                    pyautogui.hotkey('ctrl', 'w')
                    time.sleep(3)
        finally:
            self.running = False
            self.start_btn.config(state="normal")
            self.stop_btn.config(state="disabled")
            self.status_var.set("OPERAÇÃO CONCLUÍDA")

    def stop_automation(self):
        self.running = False
        self.log("⛔ Operação interrompida pelo utilizador.")

if __name__ == "__main__":
    root = tk.Tk()
    app = PyAutoGUIAutomationApp(root)
    root.mainloop()
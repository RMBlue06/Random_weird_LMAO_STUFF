import pyautogui
import tkinter as tk

class MouseTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Mouse Coordinates Tracker")

        # tamanho do ecrã
        self.w, self.h = pyautogui.size()

        # labels
        self.label_pos = tk.Label(root, text="", font=("Arial", 14))
        self.label_pos.pack(pady=10)

        self.label_norm = tk.Label(root, text="", font=("Arial", 14))
        self.label_norm.pack(pady=10)

        self.label_screen = tk.Label(root, text=f"Screen: {self.w} x {self.h}", font=("Arial", 12))
        self.label_screen.pack(pady=10)

        self.update_position()

    def update_position(self):
        x, y = pyautogui.position()

        # coordenadas normais tipo o teu exemplo
        directory_x = int(self.w * 0.08)
        directory_y = int(self.h * 0.22)

        # percentagem real do rato no ecrã
        percent_x = (x / self.w) * 100
        percent_y = (y / self.h) * 100

        self.label_pos.config(text=f"Mouse: x={x} y={y}")
        self.label_norm.config(
            text=f"Exemplo fixo: x={directory_x}, y={directory_y} | "
                 f"Percent: {percent_x:.2f}% , {percent_y:.2f}%"
        )

        self.root.after(50, self.update_position)  # atualiza 20x por segundo


if __name__ == "__main__":
    root = tk.Tk()
    app = MouseTracker(root)
    root.mainloop()
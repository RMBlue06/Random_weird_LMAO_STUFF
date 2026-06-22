import win32gui
import win32api
import time

# Configurações de Física
GRAVIDADE = 1.5
AMORTECIMENTO = 0.4 # Quanto da energia é perdida no impacto (0 a 1)

class JanelaFisica:
    def __init__(self, hwnd):
        self.hwnd = hwnd
        self.velocidade = 0

    def aplicar(self, altura_monitor):
        try:
            rect = win32gui.GetWindowRect(self.hwnd)
            x, y, x2, y2 = rect
            largura = x2 - x
            altura = y2 - y

            # Física: Aceleração
            self.velocidade += GRAVIDADE
            novo_y = int(y + self.velocidade)

            # Colisão com o "chão" (base do monitor do portátil)
            if novo_y + altura > altura_monitor:
                novo_y = altura_monitor - altura
                self.velocidade = - (self.velocidade * AMORTECIMENTO)

            # Move a janela
            win32gui.MoveWindow(self.hwnd, x, novo_y, largura, altura, True)
        except:
            pass

def iniciar_gravidade_portatil():
    # Obtém a altura real do monitor principal
    # SM_CYSCREEN dá a altura vertical em pixels
    altura_monitor = win32api.GetSystemMetrics(1) 
    
    janelas = []
    def coletar(hwnd, _):
        # Filtra para apanhar apenas janelas visíveis e úteis
        if win32gui.IsWindowVisible(hwnd):
            janelas.append(JanelaFisica(hwnd))
    
    win32gui.EnumWindows(coletar, None)
    
    print(f"Gravidade ativada para monitor de altura: {altura_monitor}px")
    
    try:
        while True:
            for j in janelas:
                j.aplicar(altura_monitor)
            time.sleep(0.03) # 30ms para fluidez máxima
    except KeyboardInterrupt:
        print("Gravidade desligada.")

if __name__ == "__main__":
    iniciar_gravidade_portatil()
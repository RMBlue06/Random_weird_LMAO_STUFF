import pyautogui

def convert_coordinates(x, y):
    w, h = pyautogui.size()

    # converter para valores relativos (0 a 1)
    x_rel = x / w
    y_rel = y / h

    # converter para estilo que usas no código
    print("\n--- RESULTADO ---")
    print(f"Resolução do ecrã: {w} x {h}")

    print(f"\nCoordenadas originais:")
    print(f"X = {x}, Y = {y}")

    print(f"\nFormato relativo (percentagem decimal):")
    print(f"x_rel = {x_rel:.6f}")
    print(f"y_rel = {y_rel:.6f}")

    print(f"\nFormato para usar no teu código:")
    print(f"directory_x = int(w * {x_rel:.6f})")
    print(f"directory_y = int(h * {y_rel:.6f})")


if __name__ == "__main__":
    print("Conversor de coordenadas (X,Y -> relativo)")
    
    x = int(input("Introduz X: "))
    y = int(input("Introduz Y: "))

    convert_coordinates(x, y)
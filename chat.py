import numpy as np
import matplotlib.pyplot as plt

def gerar_mandelbrot(x_min, x_max, y_min, y_max, largura, altura, iteracoes):
    """
    Gera o conjunto de Mandelbrot usando cálculos vetoriais com NumPy.
    """
    # Cria uma grelha de números complexos
    r1 = np.linspace(x_min, x_max, largura)
    r2 = np.linspace(y_min, y_max, altura)
    c = r1 + r2[:, None] * 1j
    
    # z começa em 0
    z = np.zeros_like(c)
    # Matriz para contar quantas iterações cada ponto leva a divergir
    div_time = np.zeros(z.shape, dtype=int)
    
    # Processo iterativo: z = z^2 + c
    for i in range(iteracoes):
        # Seleciona apenas os pontos que ainda não divergiram (abs(z) <= 2)
        mask = np.abs(z) <= 2
        z[mask] = z[mask]**2 + c[mask]
        div_time[mask] += 1
        
    return div_time

# Configurações do desenho
largura, altura = 800, 800
iteracoes = 100

# Executa o cálculo
mandel = gerar_mandelbrot(-2.0, 0.5, -1.25, 1.25, largura, altura, iteracoes)

# Cria a visualização
# O parâmetro 'extent' define os limites do gráfico no plano complexo
plt.figure(figsize=(8, 8))
plt.imshow(mandel, extent=(-2.0, 0.5, -1.25, 1.25), cmap='magma', origin='lower')
plt.colorbar(label='Iterações até divergir')
plt.title("Conjunto de Mandelbrot")
plt.xlabel("Real")
plt.ylabel("Imaginário")

# Mostra o resultado
plt.show()
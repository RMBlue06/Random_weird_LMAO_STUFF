import psutil
import time
import pymsgbox

# Configurações
tempo_limite = 60  
programa_alvo = "msedge.exe"  # Alterado para o Edge
aviso_dado = False

print("O Fiscal de Produtividade (versão Edge) está a correr...")

while True:
    # Verifica se o programa está a correr
    esta_aberto = any(p.name() == programa_alvo for p in psutil.process_iter())
    
    if esta_aberto:
        print("A vigiar o Edge...")
        time.sleep(tempo_limite)
        
        # Verifica novamente após o tempo de limite
        if any(p.name() == programa_alvo for p in psutil.process_iter()):
            # Aqui podes mudar a mensagem para ser ainda mais agressiva
            pymsgbox.alert('A trabalhar ou a ver o feed de notícias no Edge? O teu chefe agradece a dedicação!', 'Alerta de Produtividade')
    
    time.sleep(10)
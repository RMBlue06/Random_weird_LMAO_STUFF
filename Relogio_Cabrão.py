import win32com.client
import time
from datetime import datetime

def falar(texto):
    speaker = win32com.client.Dispatch("SAPI.SpVoice")
    speaker.Speak(texto)

print("O Relógio da Liberdade está a vigiar...")

while True:
    agora = datetime.now()
    
    # Define as 19:00 de hoje
    hora_saida = agora.replace(hour=19, minute=0, second=0, microsecond=0)
    
    # Calcula a diferença
    diferenca = hora_saida - agora
    total_segundos = int(diferenca.total_seconds())
    
    # Se ainda falta tempo
    if total_segundos > 0:
        horas = total_segundos // 3600
        minutos = (total_segundos % 3600) // 60
        
        # Só fala se for uma hora exata ou se faltar pouco tempo (ex: 30 min)
        if agora.minute == 0 or (horas == 0 and minutos == 30):
            mensagem = f"Ainda faltam {horas} horas e {minutos} minutos para sair. Não tenhas pressa, o trabalho nunca acaba!"
            print(mensagem)
            falar(mensagem)
    
    # Verifica a cada minuto para não consumir recursos
    time.sleep(60)
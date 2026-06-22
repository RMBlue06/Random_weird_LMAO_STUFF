import pyautogui
import requests
import time
import random
import sys
import unicodedata

# Segurança: Arrasta o rato para o CANTO SUPERIOR ESQUERDO para parar!
pyautogui.FAILSAFE = True

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

def remover_acentos(texto):
    # Remove acentos e caracteres especiais (como o ß alemão ou o ç português) 
    # para o pyautogui conseguir digitar tudo sem saltar letras
    return "".join(c for c in unicodedata.normalize('NFD', texto) if unicodedata.category(c) != 'Mn')

def obter_artigo_wikipedia(titulo):
    url = "https://pt.wikipedia.org/w/api.php"
    params = {
        "action": "query",
        "format": "json",
        "titles": titulo,
        "prop": "extracts",
        "explaintext": True,
    }
    
    resposta = requests.get(url, params=params, headers=headers, timeout=10).json()
    paginas = resposta["query"]["pages"]
    id_pagina = list(paginas.keys())[0]
    
    if id_pagina == "-1":
        raise Exception("Artigo não encontrado na Wikipédia.")
        
    texto_completo = paginas[id_pagina]["extract"]
    texto_limpo = remover_acentos(texto_completo)
    return [linha.strip() for linha in texto_limpo.split("\n") if linha.strip()]

def iniciar_escrita(linhas):
    print("\n[PASSO 2] Tens 5 SEGUNDOS para clicar no teu ficheiro de destino vazio!")
    print("[⚠️] PARA PARAR: Empurra o rato para o CANTO SUPERIOR ESQUERDO.")
    
    for i in range(5, 0, -1):
        print(f"{i}...")
        time.sleep(1)
        
    print("\n🚀 Modo Humano Ativo. A ditar texto...")
    
    try:
        for linha in linhas:
            if linha.startswith("=="):
                pyautogui.write("\n" + linha + "\n", interval=0.05)
                continue
                
            # Mexe o rato suavemente para fingir atividade física
            x, y = pyautogui.position()
            pyautogui.moveTo(x + random.randint(-10, 10), y + random.randint(-10, 10), duration=0.3)
            
            # Digitação lenta (0.12 segundos por letra)
            pyautogui.write(linha, interval=0.12)
            pyautogui.press('enter')
            
            # Pausa de "reflexão" entre parágrafos
            time.sleep(random.uniform(1.0, 3.0))
            
    except (KeyboardInterrupt, pyautogui.FailSafeException):
        print("\n[INFO] Script parado pelo utilizador.")
        sys.exit()

def menu():
    print("==================================================")
    print("       WIKIPEDIA COPIER - MENU INTERATIVO         ")
    print("==================================================")
    print("Escolhe o tema que vais 'trabalhar' hoje:")
    print("[1] História dos Estados Unidos da América")
    print("[2] História da Alemanha")
    print("[3] Sair")
    
    opcao = input("\nDigita a tua opção (1-3): ").strip()
    
    if opcao == "1":
        titulo_wiki = "História dos Estados Unidos"
    elif opcao == "2":
        titulo_wiki = "História da Alemanha"
    elif opcao == "3":
        print("A fechar... Volta para o código a sério!")
        sys.exit()
    else:
        print("Opção inválida. Tenta novamente.\n")
        return menu()
        
    print(f"\n[1] A ligar à API para descarregar a '{titulo_wiki}'...")
    try:
        linhas = obter_artigo_wikipedia(titulo_wiki)
        print(f"[SUCESSO] {len(linhas)} linhas carregadas e normalizadas para ASCII.")
        iniciar_escrita(linhas)
    except Exception as e:
        print(f"[ERRO] Não foi possível obter os dados da API: {e}")
        sys.exit()

if __name__ == "__main__":
    menu()
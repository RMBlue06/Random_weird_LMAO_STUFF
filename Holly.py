import time
import random
import sys
import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def codigo_falso():
    limpar_tela()
    print("A INICIAR COMPILAÇÃO DO CORE SYSTEM... POR FAVOR NÃO INTERROMPER.\n")
    time.sleep(1)
    
    mensagens = [
        "Connecting to database server...",
        "Optimizing neural network weights...",
        "Decrypting SSL handshake protocol...",
        "Bypassing firewall mainframes...",
        "Allocating memory buffers for heavy data stream...",
        "Clearing cache and cookies from the coffee machine...",
        "Downloading more RAM...",
        "Re-routing cyber-flux capacitor..."
    ]
    
    try:
        while True:
            if random.random() > 0.3:
                hex_code = f"0x{random.randint(2000, 9999)}::[ERR_CODE_{random.randint(100,999)}] -> "
                bytes_str = "".join(f"{random.randint(0,1)}" for _ in range(32))
                print(f"\033[92m{hex_code}{bytes_str}\033[0m") 
            else:
                print(f"\033[93m[INFO] {random.choice(mensagens)}\033[0m")
            
            time.sleep(0.05) 
            
    except KeyboardInterrupt:
        menu_secreto()

def menu_secreto():
    limpar_tela()
    print("=" * 50)
    print("   BEM-VINDO AO MODO SECRETO (PAUSA PARA O CAFÉ)   ")
    print("=" * 50)
    print("\nO teu chefe acha que estás a salvar a empresa.")
    print("O que queres fazer realmente?")
    print("1. Jogar 'Clica no Tempo Certo'")
    print("2. Voltar a parecer ocupado (Modo Hacker)")
    print("3. Sair (Alguém vem aí!)")
    
    escolha = input("\nEscolha uma opção (1-3): ")
    
    if escolha == "1":
        jogo_reflexos()
    elif escolha == "2":
        codigo_falso()
    else:
        limpar_tela()
        print("A fechar tudo de volta para a folha de Excel...")
        sys.exit()

def jogo_reflexos():
    limpar_tela()
    print("=== JOGO DOS REFLEXOS ===")
    print("Instruções: Quando vires 'AGORA!!!', carrega em ENTER o mais rápido que conseguires.")
    input("Carrega em ENTER para começar o desafio...")
    
    print("\nA preparar...")
    time.sleep(random.uniform(2.0, 5.0)) 
    
    inicio = time.time()
    input("\n🔥 AGORA!!! 🔥")
    fim = time.time()
    
    tempo_reacao = fim - inicio
    print(f"\nTeu tempo de reação: {tempo_reacao:.3f} segundos.")
    
    if tempo_reacao < 0.2:
        print("Classificação: Super-humano! Estás a desperdiçar talento nessa cadeira.")
    elif tempo_reacao < 0.4:
        print("Classificação: Decente. O café já fez efeito.")
    else:
        print("Classificação: Lentidão de funcionário público à sexta-feira à tarde.")
        
    input("\nCarrega em ENTER para voltar ao menu secreto...")
    menu_secreto()

if __name__ == "__main__":
    codigo_falso()
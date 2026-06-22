def converter_para_pao():
    # Preço médio de uma carcaça em Portugal (em euros)
    preco_pao = 0.20
    
    print("--- Conversor de Riqueza para Pão (by Gemini) ---")
    
    try:
        entrada = input("Quanto dinheiro tens na conta (em Euros)? ")
        euros = float(entrada.replace(',', '.')) # Para aceitar vírgulas
        
        quantidade_pao = euros / preco_pao
        
        print(f"\nCom {euros:.2f}€, tu podes comprar {int(quantidade_pao)} carcaças.")
        
        # Lógica de avaliação da "riqueza"
        if quantidade_pao < 50:
            status = "Situação crítica. Começas a ver as prateleiras da padaria como um restaurante de luxo."
        elif quantidade_pao < 500:
            status = "Situação estável. És o rei das sandes mistas."
        else:
            status = "Magnata da padaria! Podes abrir a tua própria fábrica de pão."
            
        print(f"Status: {status}")
        
    except ValueError:
        print("Erro: Insere apenas números, por favor. Nem para escrever valores servem?")

if __name__ == "__main__":
    while True:
        converter_para_pao()
        print("-" * 40)
        continuar = input("Queres verificar outra quantia? (s/n): ")
        if continuar.lower() != 's':
            print("Até à próxima, magnata das carcaças.")
            break
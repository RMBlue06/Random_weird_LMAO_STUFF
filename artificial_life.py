def calcular_frequencia(texto):
    frequencia = {}
    for char in texto:
        frequencia[char] = frequencia.get(char, 0) + 1
    return frequencia

def comprimir(texto):
    freq = calcular_frequencia(texto)
    # Ordena para dar códigos mais curtos aos caracteres mais frequentes
    ordenado = sorted(freq.items(), key=lambda x: x[1], reverse=True)
    
    # Cria o mapa: cada caracter ganha um índice binário
    mapeamento = {char: bin(i)[2:].zfill(5) for i, (char, _) in enumerate(ordenado)}
    
    texto_comprimido = "".join([mapeamento[char] for char in texto])
    return texto_comprimido, mapeamento

def descomprimir(texto_binario, mapeamento):
    # Inverte o mapa para facilitar a busca (binário -> caracter)
    mapa_inverso = {v: k for k, v in mapeamento.items()}
    
    # Decodifica de 5 em 5 bits (como definimos zfill(5))
    resultado = ""
    for i in range(0, len(texto_binario), 5):
        chunk = texto_binario[i:i+5]
        resultado += mapa_inverso[chunk]
    return resultado

# --- Execução ---
mensagem = "a computacao pura e fascinante"

# 1. Comprimir
codigo_binario, mapa = comprimir(mensagem)
print(f"Mensagem Original: {mensagem}")
print(f"Código Binário: {codigo_binario}")

# 2. Descomprimir
mensagem_original = descomprimir(codigo_binario, mapa)
print(f"Mensagem Descomprimida: {mensagem_original}")

# Comparação
tamanho_original = len(mensagem) * 8 # 8 bits por char ASCII
tamanho_novo = len(codigo_binario)
print(f"\nEficiência: {tamanho_original} bits originais vs {tamanho_novo} bits comprimidos")
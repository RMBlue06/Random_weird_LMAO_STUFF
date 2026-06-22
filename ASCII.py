import streamlit as st
from PIL import Image, ImageEnhance

# Configuração da página
st.set_page_config(page_title="Gerador de ASCII Art", layout="wide")

# Lista de caracteres (mais denso para menos denso)
ASCII_CHARS = ["@", "#", "S", "%", "?", "*", "+", ";", ":", ",", "."]

def processar_imagem(image, new_width, contrast, invert):
    # 1. Ajuste de contraste
    enhancer = ImageEnhance.Contrast(image)
    image = enhancer.enhance(contrast)
    
    # 2. Redimensionamento mantendo proporção
    width, height = image.size
    ratio = height / width / 1.65  # 1.65 compensa altura do caractere
    new_height = int(new_width * ratio)
    image = image.resize((new_width, new_height))
    
    # 3. Escala de cinza
    image = image.convert("L")
    
    # 4. Inverter se necessário
    if invert:
        image = Image.eval(image, lambda x: 255 - x)
        
    # 5. Mapeamento para ASCII
    pixels = image.getdata()
    chars = "".join([ASCII_CHARS[pixel // 25] for pixel in pixels])
    
    # Formatação das linhas
    return "\n".join([chars[i:(i + new_width)] for i in range(0, len(chars), new_width)])

# Interface Streamlit
st.title("🎨 Gerador de ASCII Art Profissional")
st.sidebar.header("Configurações")

uploaded_file = st.sidebar.file_uploader("Suba uma imagem...", type=["jpg", "jpeg", "png"])

if uploaded_file:
    image = Image.open(uploaded_file)
    
    # Controles na barra lateral
    width = st.sidebar.slider("Largura (Resolução)", 50, 400, 150)
    contrast = st.sidebar.slider("Contraste", 0.5, 3.0, 1.0)
    invert = st.sidebar.checkbox("Inverter cores")
    
    # Colunas para visualização
    col1, col2 = st.columns(2)
    with col1:
        st.image(image, caption='Original', use_container_width=True)
        
    # Processamento
    ascii_art = processar_imagem(image, width, contrast, invert)
    
    with col2:
        st.subheader("Resultado ASCII")
        st.code(ascii_art, language=None)
        st.download_button("Baixar arquivo .txt", ascii_art, file_name="ascii_art.txt")
else:
    st.info("Por favor, envie uma imagem na barra lateral para começar.")
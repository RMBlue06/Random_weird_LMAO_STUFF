from ursina import *

app = Ursina()

# Criamos uma câmara livre para poderes voar e inspecionar os modelos
EditorCamera()

# Criamos um cubo no centro do ecrã para servir de teste
objeto_teste = Entity(model='plane', texture='brick', scale=2)

# Criamos um texto simples no ecrã para te ajudar com os controlos
Text(
    text="Usa o BOTAO DIREITO do rato para rodar a camara.\n"
         "Usa o SCROLL do rato para dar Zoom.\n"
         "Altera o 'model=' no codigo para veres as outras formas!",
    position=(-0.7, 0.4),
    scale=1.5
)

app.run()
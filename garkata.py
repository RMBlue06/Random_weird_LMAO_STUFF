from ursina import * # Esta linha é obrigatória para o 'Entity' existir

app = Ursina()
# --- 1. O MAPA (Configuração de Teste) ---
mapa = Entity(
    model='spin_the_wheel_fallout_76.glb',
    collider=None,
    scale=1,
    position=(0, -20, 10), # Se -20 funcionou no editor, mete -20 aqui
    double_sided=True
)
# Adicionamos luz para ver se o problema é o mapa estar "às escuras"
EditorCamera() # Deixamos isto ligado para poderes mover o rato e olhar em volta
DirectionalLight(parent=scene, y=2, z=3, shadows=True)
app.run()
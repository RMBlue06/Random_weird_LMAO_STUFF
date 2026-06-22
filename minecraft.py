from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import math
from pathlib import Path

app = Ursina()

# Configuração de caminhos
application.asset_folder = Path(r"C:\Users\RFMarques\Desktop\Rfm_Apps\Automatizar_cenas")

# --- MUNDO ---
# Mapa em Y=-40 como pediste
mapa = Entity(model='spin_the_wheel_fallout_76.glb', collider='box', scale=0.01, position=(0, -40, 0), double_sided=True)

# Chão em Y=-30 (para garantir que caminhas acima do mapa)
chao_fisico = Entity(model='plane', collider='box', scale=(500, 1, 500), position=(0, -30, 0), visible=False)

# --- JOGADOR E ARMA ---
player = FirstPersonController(gravity=1, speed=10)
player.position = (0, -28, 0) # Posicionado logo acima do chão

arma = Entity(parent=camera, model='laser_rifle.glb', scale=0.08, position=(0.3, -0.4, 0.6), rotation=(0, 270, 0))

# --- CLASSE INIMIGO ---
class Inimigo(Entity):
    def __init__(self, position=(0, 0, 0)):
        super().__init__(
            model='fallout_t-51_power_armor.glb', 
            scale=0.8, 
            position=position, 
            collider='box'
        )
        self.vida = 30

    def update(self):
        dist = distance(self.position, player.position)
        if dist < 20 and dist > 3:
            self.look_at(player)
            self.rotation_x = 0
            self.position += self.forward * 0.02
            # Forçar o Y no nível do chão (-30) para não flutuar
            self.y = -30 + 0.5 

    def sofrer_dano(self, dano):
        self.vida -= dano
        self.blink(color.red, duration=0.1)
        if self.vida <= 0:
            destroy(self, delay=0.5)

# Spawn do inimigo
Inimigo(position=(10, -29, 10))

# --- LÓGICA DE TIRO ---
def input(key):
    if key == 'left mouse down':
        # Animação da arma
        arma.animate_position((0.3, -0.5, 0.55), duration=0.05)
        invoke(lambda: setattr(arma, 'position', (0.3, -0.4, 0.6)), delay=0.05)
        
        # Raycast
        hit_info = raycast(camera.world_position, camera.forward, distance=100)
        if hit_info.hit and isinstance(hit_info.entity, Inimigo):
            hit_info.entity.sofrer_dano(10)
        
        # Efeito laser
        laser = Entity(parent=camera, model='cube', color=color.red, scale=(0.05, 0.05, 10), position=(0.4, -0.1, 5))
        destroy(laser, delay=0.05)

app.run()
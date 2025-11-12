import pygame


# ====================================================================================
#   sonidos.py (modulo class Sonidos) ... Carga de archivos de la ruta: 'assets/audio'
#
# ------------------------------------------------------------------------------------
class Sonidos:
    def __init__(self):
        pygame.mixer.init()
        self.sonidos = self.cargar_sonidos()

    def cargar_sonidos(self):
        """Cargar todos los sonidos en un diccionario."""
        RUTA = "assets/audio/"

        return {
            "bonus_level_up": self.cargar_sonido(f"{RUTA}bonus-level-up.mp3", 0.8),

            "fireworks": self.cargar_sonido(f"{RUTA}fireworks.mp3", 0.9),

            "gameover_mario": self.cargar_sonido(f"{RUTA}gameover_mario.mp3", 0.7),

            "salto": self.cargar_sonido(f"{RUTA}jumpbros.ogg", 0.2),

            "musica_mario_tuberias": self.cargar_sonido(f"{RUTA}mario-tuberias.mp3", 0.7),

            "musica_principal": self.cargar_sonido(f"{RUTA}musica-mario-bros.mp3", 0.07),

            "oh_no": self.cargar_sonido(f"{RUTA}oh-no.mp3", 0.7),

            "get_coin": self.cargar_sonido(f"{RUTA}p-ping.mp3", 0.2),

            "seta": self.cargar_sonido(f"{RUTA}seta.mp3", 0.8),

            "aplasta_goomba": self.cargar_sonido(f"{RUTA}squit.mp3", 0.8),

            "entrar_tuberia": self.cargar_sonido(f"{RUTA}entrar-tuberia.mp3", 0.7),

            "estrella": self.cargar_sonido(f"{RUTA}estrella.mp3", 0.8),

            "level_up": self.cargar_sonido(f"{RUTA}level-up.mp3", 0.7),

            "mario_lose_life": self.cargar_sonido(f"{RUTA}mario-lose-life.mp3", 0.8),

            "power_up": self.cargar_sonido(f"{RUTA}power-up.mp3", 0.8),
        }

    def cargar_sonido(self, ruta, volumen=1.0):
        """Carga un sonido específico con el volumen indicado."""
        sonido = pygame.mixer.Sound(ruta)
        sonido.set_volume(volumen)
        return sonido

    def reproducir(self, nombre, duracion=None):
        """Reproduce un sonido si está en el diccionario."""
        if nombre in self.sonidos and nombre == "musica_principal":
            self.sonidos[nombre].play(loops=-1)
        
        elif nombre in self.sonidos:
            if duracion == None:
                self.sonidos[nombre].play()
            else:
                self.sonidos[nombre].play(maxtime=duracion)



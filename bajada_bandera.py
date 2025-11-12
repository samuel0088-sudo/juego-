import pygame
from marioniveles import NIVEL_1_1



# ====================================================================================
#   bajada_bandera.py (modulo class BajadaBandera)
# 
#   -> Secuencia final de Mario bajando la bandera
#
# ------------------------------------------------------------------------------------
class BajadaBandera(pygame.sprite.Sprite):
    def __init__(self, game, nivel, con_bajada=True):
        super().__init__()
        self.game = game
        self.nivel = nivel
        self.con_bajada = con_bajada

        self.TX = self.game.TILE_X
        self.TY = self.game.TILE_Y

        # Sprite sheet
        self.spritesheet_img_rect = self.game.obtener_grafico("bandera-py-ssheet.png")
        self.image = self.spritesheet_img_rect[0]
        self.rect = self.spritesheet_img_rect[1]

        self.ancho_ssheet = self.image.get_width()
        self.alto_ssheet = self.image.get_height()
        self.numero_sprites_ssheet = self.ancho_ssheet // (self.TX * 2)
        self.rango_animacion = (0, 3) # fotogramas animacion-mario (0, 1, 2)

        # Recorte de sprites y los almacenamos individualmente en una LISTA:
        self.anim_index = 0
        self.lista_imagenes = []

        for i in range(self.numero_sprites_ssheet):
            img = pygame.Surface((self.TX * 2, self.TY), pygame.SRCALPHA)
            img.blit(self.image, (0, 0), (i * (self.TX * 2), 0, self.TX * 2, self.TY))
            # img.set_colorkey((255, 255, 255))
            self.lista_imagenes.append(img)
        
        self.image = self.lista_imagenes[self.anim_index]

        # self.rect.x = (self.game.END_WORLD_SCROLL[self.nivel - 1] * self.game.ESCALA) + (self.TX * 10)
        if self.con_bajada:
            self.rect.x = self.game.scroll_x + self.TX * 10 - (3 * self.game.ESCALA)
        else:
            self.rect.x = (self.game.END_WORLD_SCROLL[self.nivel - 1] * self.game.ESCALA) + (self.TX * 10)
        
        self.rect.y = 3 * self.TY

        self.TOPE_BAJO = 10 * self.TY
        self.TOPE_MARIO = 11 * self.TY

        # Reloj animaciones:
        self.ultimo_update = pygame.time.get_ticks()
        self.VEL_FRAMES_ANIMA = 120
    









    def update(self):
        self.actualizar_animacion()

        if not self.con_bajada:
            if self.game.estado_juego["transicion_nivel_superado"]:
                self.kill()
            return
        
        if self.rect.y >= self.TOPE_BAJO:
            self.rect.y = self.TOPE_BAJO
        
        if self.game.mario.rect.y >= self.TOPE_MARIO and self.game.estado_juego["transicion_nivel_superado"]:
            self.game.mario.rect.y = self.TOPE_MARIO
        
        if self.rect.y >= self.TOPE_BAJO and self.game.mario.rect.y >= self.TOPE_MARIO:
            if not self.game.estado_juego["transicion_nivel_superado_entrar_castillo"]:
                self.game.resetear_estados_juego()
                self.game.estado_juego["transicion_nivel_superado_entrar_castillo"] = True
                
            return
        
        self.rect.y += 1 * self.game.ESCALA
    







    def actualizar_animacion(self):
        ahora = pygame.time.get_ticks()

        if ahora - self.ultimo_update > self.VEL_FRAMES_ANIMA:
            self.ultimo_update = ahora
            self.anim_index += 1

            if self.anim_index >= self.rango_animacion[1]:
                self.anim_index = self.rango_animacion[0]
            
            self.image = self.lista_imagenes[self.anim_index]


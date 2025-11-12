import pygame
from marioniveles import NIVEL_1_1



# ====================================================================================
#   monedas.py (modulo class Moneda) ... lógica de los items-bonus 'moneda'
#
# ------------------------------------------------------------------------------------
class Moneda(pygame.sprite.Sprite):
    ARRAY_DESACTIVADAS = []

    def __init__(self, game, index, x, y, multiplyByTile, marcador=False):
        super().__init__()
        self.game = game
        self.marcador = marcador
        self.BONUS = 200    # 200 ptos
        self.index = index
        Moneda.ARRAY_DESACTIVADAS.append(self.index)

        self.TX = self.game.TILE_X
        self.TY = self.game.TILE_Y

        # Sprite sheet
        self.spritesheet_img_rect = self.game.obtener_grafico("coins-ssheet.png")
        self.image = self.spritesheet_img_rect[0]
        self.rect = self.spritesheet_img_rect[1]

        self.ancho_ssheet = self.image.get_width()
        self.numero_sprites_ssheet = self.ancho_ssheet // self.TX
        self.rango_animacion = (0, 6) # fotogramas animacion-goomba (0, 1, 2, 3, 4, 5)

        # Recorte de sprites y los almacenamos individualmente en una LISTA:
        self.anim_index = 0
        self.lista_imagenes = []

        for i in range(self.numero_sprites_ssheet):
            img = pygame.Surface((self.TX, self.TY), pygame.SRCALPHA)
            img.blit(self.image, (0, 0), (i * self.TX, 0, self.TX, self.TY))
            # img.set_colorkey((255, 255, 255))
            self.lista_imagenes.append(img)
        
        self.image = self.lista_imagenes[self.anim_index]

        # Posición:
        self.rect = self.image.get_rect()
        self.rect.x = x * self.TX if multiplyByTile else x
        self.rect.x += self.game.scroll_x
        self.rect.y = y * self.TY if multiplyByTile else y
        print(self.index)

        if self.marcador:
            self.rect.center = (x, y)

        # Movimiento:
        self.vel_y = -1 * self.game.ESCALA
        self.TOPE_RECORRIDO = self.rect.y - (self.TY * 2)

        # Velocidad de las animaciones:
        self.ultimo_update = pygame.time.get_ticks()
        self.VEL_FRAMES_ANIMA = 20

        if not self.marcador:
            self.sonido_coin()
            self.game.monedas += 1
            self.game.puntos += self.BONUS

            if self.index != 2002:
                NIVEL_1_1[self.index] = 41# cambiarlo a block-desactivado

    
    






    def update(self):
        if self.marcador:
            return
        
        if self.rect.y <= self.TOPE_RECORRIDO:
            self.kill()
        
        self.rect.y += self.vel_y
        self.actualizar_animacion()








    def sonido_coin(self):
        self.game.sonidos.reproducir("get_coin")

    








    def actualizar_animacion(self):
        ahora = pygame.time.get_ticks()

        if ahora - self.ultimo_update > self.VEL_FRAMES_ANIMA:
            self.ultimo_update = ahora
            self.anim_index += 1

            if self.anim_index >= self.rango_animacion[1]:
                self.anim_index = self.rango_animacion[0]

            self.image = self.lista_imagenes[self.anim_index]



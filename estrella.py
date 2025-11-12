import pygame
from marioniveles import NIVEL_1_1
from funciones import manejar_colisiones_obstaculos



class EstrellaItem(pygame.sprite.Sprite):
    ARRAY_DESACTIVADAS = []

    def __init__(self, game, index, x, y, multiplyByTile):
        super().__init__()
        self.game = game
        self.index = index
        EstrellaItem.ARRAY_DESACTIVADAS.append(self.index)

        self.TX = self.game.TILE_X
        self.TY = self.game.TILE_Y

        # Sprite sheet
        self.spritesheet_img_rect = self.game.obtener_grafico("estrella-py.png")
        self.image = self.spritesheet_img_rect[0]
        self.rect = self.spritesheet_img_rect[1]

        self.ancho_ssheet = self.image.get_width()
        self.numero_sprites_ssheet = self.ancho_ssheet // self.TX
        self.rango_animacion = (0, 5) # fotogramas animacion-goomba (0, 1, 2, 3, 4)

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

        # Movimiento:
        self.vel_x = 1 * self.game.ESCALA
        self.vel_y = 0

        self.en_suelo = False
        self.POTENCIA_SALTO = -14.2

        # CONST 'horizontal' y 'vertical':
        self.DIRECC_VERTICAL = 'ver'
        self.DIRECC_HORIZONTAL = 'hor'

        # Velocidad de las animaciones:
        self.ultimo_update = pygame.time.get_ticks()
        self.VEL_FRAMES_ANIMA = 90

        # World-limit-bottom:
        self.WORLD_LIMIT_BOTTOM = self.game.TILE_Y * self.game.FILAS

        # Velocidad de las animaciones:
        self.ultimo_update = pygame.time.get_ticks()
        self.VEL_FRAMES_ANIMA = 60

        self.sonido_seta()
        NIVEL_1_1[self.index] = 41 # cambiarlo a block-desactivado
    
    






    def update(self):
        if not self.game.estado_juego["en_juego"]:
            return
        
        self.aplicar_gravedad()
        manejar_colisiones_obstaculos(self, self.DIRECC_VERTICAL)

        self.movimiento()
        manejar_colisiones_obstaculos(self, self.DIRECC_HORIZONTAL)

        self.actualizar_animacion()
    







    def aplicar_gravedad(self):
        self.vel_y += self.game.GRAVEDAD
        self.rect.y += int(self.vel_y)
        self.en_suelo = False # se actualizará en colisiones
    







    def saltar(self):
        if self.en_suelo:
            self.vel_y = self.POTENCIA_SALTO
            self.en_suelo = False
    









    def movimiento(self):
        self.saltar()

        self.rect.x += self.vel_x

        if self.rect.y > self.WORLD_LIMIT_BOTTOM:
            print("item-eliminado")
            self.kill()
    







    def actualizar_animacion(self):
        ahora = pygame.time.get_ticks()

        if ahora - self.ultimo_update > self.VEL_FRAMES_ANIMA:
            self.ultimo_update = ahora
            self.anim_index += 1

            if self.anim_index >= self.rango_animacion[1]:
                self.anim_index = self.rango_animacion[0]
            
            self.image = self.lista_imagenes[self.anim_index]
    







    def sonido_seta(self):
        self.game.sonidos.reproducir("seta")




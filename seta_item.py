import pygame
from marioniveles import NIVEL_1_1
from funciones import manejar_colisiones_obstaculos



# ====================================================================================
#   seta_item.py (modulo class SetaItem) ... lógica de los items 'seta'
#
# ------------------------------------------------------------------------------------
class SetaItem(pygame.sprite.Sprite):
    ARRAY_DESACTIVADAS = []

    def __init__(self, game, index, x, y, multiplyByTile, extra=False):
        super().__init__()
        self.game = game
        self.extra = extra
        self.BONUS = 1000    # 1000 ptos
        self.index = index
        SetaItem.ARRAY_DESACTIVADAS.append(self.index)

        self.TX = self.game.TILE_X
        self.TY = self.game.TILE_Y

        # Sprite sheet
        nombreArchivo = "smb-seta-vida.png" if self.extra else "smb-seta.png"
        self.spritesheet_img_rect = self.game.obtener_grafico(nombreArchivo)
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

        # Movimiento:
        self.vel_x = 1 * self.game.ESCALA
        self.vel_y = 0

        self.en_suelo = False # Solo por si acaso da error el la funcion del modulo funciones (colisiones)

        # CONST 'horizontal' y 'vertical':
        self.DIRECC_VERTICAL = 'ver'
        self.DIRECC_HORIZONTAL = 'hor'

        # Velocidad de las animaciones:
        self.ultimo_update = pygame.time.get_ticks()
        self.VEL_FRAMES_ANIMA = 90

        # World-limit-bottom:
        self.WORLD_LIMIT_BOTTOM = self.game.TILE_Y * self.game.FILAS

        # Bonificacion 1000ptos:
        self.sonido_seta()
        self.game.puntos += self.BONUS
        NIVEL_1_1[self.index] = 41# cambiarlo a block-desactivado
    
    






    def update(self):
        if not self.game.estado_juego["en_juego"]:
            return
        
        self.aplicar_gravedad()
        manejar_colisiones_obstaculos(self, self.DIRECC_VERTICAL)

        self.movimiento()
        manejar_colisiones_obstaculos(self, self.DIRECC_HORIZONTAL)
        
        # Chequear colisión con Mario
        self.manejar_colision_vs_mario()
    









    def aplicar_gravedad(self):
        self.vel_y += self.game.GRAVEDAD
        self.rect.y += int(self.vel_y)
    









    def movimiento(self):
        self.rect.x += self.vel_x

        
        if self.rect.y > self.WORLD_LIMIT_BOTTOM:
            print("item-eliminado")
            self.kill()
    







    def sonido_seta(self):
        self.game.sonidos.reproducir("seta")


    def manejar_colision_vs_mario(self):
        """Detectar colisión con Mario y hacerlo crecer"""
        try:
            mario = list(self.game.listas_sprites["mario"])[0]
        except (IndexError, KeyError):
            return
        
        # Rect de la seta ajustado al scroll
        seta_rect = self.rect.copy()
        seta_rect.x -= self.game.scroll_x
        
        # Verificar colisión
        if mario.rect.colliderect(seta_rect):
            mario.es_grande = True
            self.kill()  # Eliminar la seta



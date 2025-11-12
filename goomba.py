import pygame
from marioniveles import NIVEL_1_1
from funciones import manejar_colisiones_obstaculos



# ====================================================================================
#   goomba.py (modulo class Goomba) ... lógica del Goomba
#
# ------------------------------------------------------------------------------------
class Goomba(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        super().__init__()
        self.game = game

        self.TX = self.game.TILE_X
        self.TY = self.game.TILE_Y

        # Sprite sheet
        self.spritesheet_img_rect = self.game.obtener_grafico("goomba-ssheet.png")
        self.image = self.spritesheet_img_rect[0]
        self.rect = self.spritesheet_img_rect[1]

        self.ancho_ssheet = self.image.get_width()
        self.alto_ssheet = self.image.get_height()
        self.numero_sprites_ssheet = self.ancho_ssheet // self.TX
        self.rango_animacion = (0, 2) # fotogramas animacion-goomba (0, 1)

        # Recorte de sprites y los almacenamos individualmente en una LISTA:
        self.anim_index = 0
        self.lista_imagenes = []

        for i in range(self.numero_sprites_ssheet):
            img = pygame.Surface((self.TX, self.TY), pygame.SRCALPHA)
            img.blit(self.image, (0, 0), (i * self.TX, 0, self.TX, self.TY))
            # img.set_colorkey((255, 255, 255))
            self.lista_imagenes.append(img)
        
        self.image = self.lista_imagenes[self.anim_index]

        # Posición y velocidad
        self.rect = self.image.get_rect()
        self.rect.x = x * self.TX
        self.rect.y = y * self.TY
        self.vel_x = -(1 + self.game.ESCALA / 10)
        self.vel_y = 0

        # Activo / Parado:
        self.activo = False
        self.DISTANCIA_ACTIVACION = self.game.COLUMNAS * self.TX
        # self.pos_x_mario = self.game.scroll_x + self.game.INI_POS_MARIO[0] * self.TX

        # Aplastado:
        self.aplastado = False

        # CONST 'horizontal' y 'vertical':
        self.DIRECC_VERTICAL = 'ver'
        self.DIRECC_HORIZONTAL = 'hor'

        # Velocidad de las animaciones:
        self.ultimo_update = pygame.time.get_ticks()
        self.VEL_FRAMES_ANIMA = 270

        # Callback Goomba-dies despues aplastado:
        self.ultimo_update_aplastado = pygame.time.get_ticks()
        self.DELAY_APLASTADO_DIE = 500
    










    def update(self):
        if not self.game.estado_juego["en_juego"]:
            return
        
        self.aplicar_gravedad()
        manejar_colisiones_obstaculos(self, self.DIRECC_VERTICAL)

        self.movimiento()
        manejar_colisiones_obstaculos(self, self.DIRECC_HORIZONTAL)

        self.manejar_colisiones_invisibles()
        self.manejar_colision_vs_mario_con_aplastar()

        self.actualizar_animacion()
    








    def aplicar_gravedad(self):
        self.vel_y += self.game.GRAVEDAD
        self.rect.y += int(self.vel_y)
    








    def movimiento(self):
        """Goombas inicialmente quietos hasta que Mario este cerca"""
        if not self.activo and abs(self.get_pos_x_mario() - self.rect.x) <= self.DISTANCIA_ACTIVACION:
            self.activo = True
        
        if self.activo:
            self.rect.x += self.vel_x
    







    def get_pos_x_mario(self):
        return self.game.scroll_x + self.game.INI_POS_MARIO[0] * self.TX
    











    
    def manejar_colisiones_invisibles(self):
        for col_inv in self.game.lista_triggers.TRIGGERS:
            if self.rect.colliderect(col_inv):
                self.vel_x *= -1
    








    def manejar_colision_vs_mario_con_aplastar(self):
        """Deteccion de colision Goomba vs Mario, con opcion de aplastar a Goomba"""
        if self.game.CHEAT_ESTRELLA:
            return
        
        mario = list(self.game.listas_sprites["mario"])[0]

        # Ajustamos solo el rect del Goomba al scroll
        goomba_rect = self.rect.copy()
        goomba_rect.x -= self.game.scroll_x  # OJO: es -= porque Goomba se desplaza con el fondo

        if mario.rect.colliderect(goomba_rect):
            # Mario aplasta al Goomba si lo toca desde arriba (cabeza)
            if mario.vel_y > 0 and mario.rect.bottom <= self.rect.top + self.TY:
                # Goomba muere instantáneamente
                self.kill()
                mario.vel_y = mario.POTENCIA_SALTO
                self.game.sonidos.reproducir("aplasta_goomba")

            else:
                self.game.vidas -= 1
                self.game.scroll_x_backup = self.game.scroll_x
                self.game.resetear_estados_juego()
                self.game.estado_juego["transicion_vida_menos"] = True
                self.game.mario.vel_y = self.game.mario.POTENCIA_SALTO * 1.4
                self.game.mario.ultimo_update_vida_menos = pygame.time.get_ticks()
                self.game.sonidos.sonidos["musica_principal"].stop()
                self.game.sonidos.reproducir("mario_lose_life")
                print("vida-menos")
    









    """ def manejar_colision_vs_mario(self):
        # Creamos una copia temporal del rect, ajustado al scroll
        rect_visible = self.rect.copy()
        rect_visible.x -= self.game.scroll_x

        # Guardamos el rect original
        rect_original = self.rect
        self.rect = rect_visible  # Temporalmente, para que spritecollide funcione

        colision = pygame.sprite.spritecollide(self, self.game.listas_sprites["mario"], False)

        # Restauramos el rect original
        self.rect = rect_original  

        if colision:
            self.game.vidas = 99
            self.game.new_game()
            print("vida-menos") """
    








    
    def actualizar_animacion(self):
        if self.aplastado:
            # Mostrar la animación de aplastar (imagen index 2 = aplastado)
            self.image = self.lista_imagenes[2]

            ahora = pygame.time.get_ticks()

            # Después del delay, eliminar completamente el sprite
            if ahora - self.ultimo_update_aplastado > self.DELAY_APLASTADO_DIE:
                self.kill()  # Elimina el sprite de todos los grupos
            
            return
        
        ahora = pygame.time.get_ticks()

        if ahora - self.ultimo_update > self.VEL_FRAMES_ANIMA:
            self.ultimo_update = ahora
            self.anim_index += 1

            if self.anim_index >= self.rango_animacion[1]:
                self.anim_index = self.rango_animacion[0]

            self.image = self.lista_imagenes[self.anim_index]




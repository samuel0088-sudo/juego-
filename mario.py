import pygame
from monedas import Moneda
from seta_item import SetaItem
from textos import Textos
from marioniveles import NIVEL_1_1



class Mario(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        super().__init__()
        self.game = game

        self.TX = self.game.TILE_X
        self.TY = self.game.TILE_Y

        # Sprite sheet
        self.spritesheet_img_rect = self.game.obtener_grafico("mario-ss1.png")
        self.image = self.spritesheet_img_rect[0]
        self.rect = self.spritesheet_img_rect[1]

        self.ancho_ssheet = self.image.get_width()
        self.alto_ssheet = self.image.get_height()
        self.numero_sprites_ssheet = self.ancho_ssheet // self.TX
        self.rango_animacion = (1, 4) # fotogramas animacion-mario (1, 2, 3)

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
        # self.rect.inflate_ip(-2, 0)

        # Dirección, aceleracion, limites y físicas:
        # VALORES RELATIVOS A LA HORIZONTAL:
        self.DIRECC_HORIZONTAL = 'hor'
        self.acc = 0    # Aceleracion (vel) del personaje
        self.acc_acum = 0   # Aceleracion-acumulada (solo para poder saltar más)
        self.flip = False
        self.VEL_MAX = 7.5
        self.ACELERACION = 0.14
        self.DECELERACION = 0.2

        # VALORES RELATIVOS A LA VERTICAL:
        self.DIRECC_VERTICAL = 'ver'
        self.vel_y = 0
        self.GRAVEDAD = self.game.GRAVEDAD
        self.en_suelo = False
        self.saltando = False
        #POTENCIA_SEGUN_ESCALA = [0, -7.4, -9.8, -12.6, -14.1]
        POTENCIA_SEGUN_ESCALA = [0, -10.5, -14.0, -18.5, -22.5]
        self.POTENCIA_SALTO = POTENCIA_SEGUN_ESCALA[self.game.ESCALA]
        #POTENCIA_EXTRA_SEGUN_ESCALA = [0, 3.9, 2.6, 1.7, 1.4]
        POTENCIA_EXTRA_SEGUN_ESCALA = [0, 2.2, 1.6, 1.2, 1.0]
        self.POT_EXTRA = POTENCIA_EXTRA_SEGUN_ESCALA[self.game.ESCALA]
        """ self.POTENCIA_SALTO = -12.8
        self.POT_EXTRA = 1.75 """

        # Velocidad de las animaciones:
        self.ultimo_update = pygame.time.get_ticks()
        self.VEL_FRAMES_ANIMA = 90

        # Duracion transicion vida-menos:
        self.ultimo_update_vida_menos = pygame.time.get_ticks()
        self.DURACION_TRANSICION_VIDA_MENOS = 2500
        self.DURACION_TRANSICION_NEXT_VIDA = 3200

        # Estado de tamaño (pequeño o grande):
        self.es_grande = False
    
    


    

    
    
    
    
    
    
    
    def update(self):
        """Mediante varios 'if' solo ejecutamos lo relativo al 'estado_juego'"""
        # TRANSICION VIDA-MENOS:
        if self.game.estado_juego["transicion_vida_menos"]:
            if pygame.time.get_ticks() - self.ultimo_update_vida_menos > self.DURACION_TRANSICION_VIDA_MENOS:
                self.ultimo_update_vida_menos = pygame.time.get_ticks()

                if self.game.vidas > 0:
                    txt_info_vidas = Textos(self.game, f" x {self.game.vidas}", 48, self.game.pantalla.get_width() / 2, self.game.pantalla.get_height() / 2, self.game.BLANCO_MARCADORES, negrita=True)
                    self.game.listas_sprites["textos"].add(txt_info_vidas)

                self.game.resetear_estados_juego()
                self.game.estado_juego["transicion_next_vida"] = True
                self.game.listas_sprites["enemigos"].empty()
            
            self.aplicar_gravedad()
            self.actualizar_animacion()
            return
        
        # TRANSICION NEXT-VIDA:
        if self.game.estado_juego["transicion_next_vida"]:
            if pygame.time.get_ticks() - self.ultimo_update_vida_menos > self.DURACION_TRANSICION_NEXT_VIDA:
                self.game.resetear_estados_juego()
                self.game.estado_juego["en_juego"] = True
                self.game.new_game()
            
            if self.game.vidas > 0:
                self.rect.center = (self.game.pantalla.get_width() / 2.3, self.game.pantalla.get_height() / 2)
                self.image = self.lista_imagenes[0]
            
            MIDDLE_WORLD = (self.game.END_WORLD_SCROLL[self.game.nivel - 1] * self.game.ESCALA) / 2
            self.game.scroll_x = 170 if self.game.scroll_x_backup < MIDDLE_WORLD else MIDDLE_WORLD
            return
        
        # TRANSICION YENDO HACIA PUERTA CASTILLO:
        if self.game.estado_juego["transicion_nivel_superado_entrar_castillo"]:
            self.aplicar_gravedad()
            self.andar_hacia_castillo()
            self.actualizar_animacion()
            return
        
        # TRANSICION BAJANDO BANDERA:
        if self.game.estado_juego["transicion_nivel_superado"]:
            self.aplicar_gravedad_desliza_mastil()
            self.actualizar_animacion()
            return
        
        # CUALQUIER OTRO CASO DISTINTO A en_juego... RETURN:
        if not self.game.estado_juego["en_juego"]:
            return
        
        # ESTA ES LA PARTE MAS HABITUAL 'en_juego':
        self.mover()
        self.actualizar_animacion()   
    
    
    
    
    










    def mover(self):
        """Controles-Mario y movimiento (vertical y horizontal)"""

        self.aplicar_gravedad()

        teclas = pygame.key.get_pressed()

        if teclas[pygame.K_LEFT]:
            self.gestionar_aceleracion(self.flip)
            self.flip = True
        
        elif teclas[pygame.K_RIGHT]:
            self.gestionar_aceleracion(self.flip)
            self.flip = False
        
        else:
            if self.acc > 0:
                self.acc -= self.DECELERACION
                self.acc = 0 if self.acc < 0 else self.acc

                self.acc_acum -= self.DECELERACION
                self.acc_acum = 0 if self.acc_acum < 0 else self.acc_acum

            else:
                self.acc += self.DECELERACION
                self.acc = 0 if self.acc > 0 else self.acc

                self.acc_acum += self.DECELERACION
                self.acc_acum = 0 if self.acc_acum > 0 else self.acc_acum
                
        
        # Saltar con la flecha ARRIBA (antes con espacio)
        if teclas[pygame.K_UP]:
            self.saltar()
        
        self.manejar_colisiones_obstaculos(self.DIRECC_HORIZONTAL)

        # Mover scroll (mario no se mueve realmente):
        self.game.scroll_x += self.acc
        self.limites_mundo()
    
    
    
    




    
    def gestionar_aceleracion(self, flip):
        if flip:
            self.acc -= self.ACELERACION
            self.acc = -self.VEL_MAX if self.acc < -self.VEL_MAX else self.acc

            self.acc_acum -= self.ACELERACION
            self.acc_acum = -self.VEL_MAX if self.acc_acum < -self.VEL_MAX else self.acc_acum
            
        else:
            self.acc += self.ACELERACION
            self.acc = self.VEL_MAX if self.acc > self.VEL_MAX else self.acc

            self.acc_acum += self.ACELERACION
            self.acc_acum = self.VEL_MAX if self.acc_acum > self.VEL_MAX else self.acc_acum
    









    def aplicar_gravedad(self):
        self.vel_y += self.GRAVEDAD
        self.rect.y += int(self.vel_y)
        self.en_suelo = False  # se actualizará en colisiones

        self.manejar_colisiones_obstaculos(self.DIRECC_VERTICAL)
    





    def aplicar_gravedad_desliza_mastil(self):
        self.rect.y += 2.8 # GRAVEDAD LEVE (solo para desliza-mastil)
        self.en_suelo = False  # se actualizará en colisiones

        self.manejar_colisiones_obstaculos(self.DIRECC_VERTICAL)
    

    






    def saltar(self):
        if self.en_suelo:
            self.vel_y = self.POTENCIA_SALTO - abs(self.acc_acum / self.POT_EXTRA)
            self.en_suelo = False
            self.saltando = True
            self.game.sonidos.reproducir("salto")
    
    
    
    








    def manejar_colisiones_obstaculos(self, hor_ver):
        """Checkeamos los tiles del escenario que son 'solidos' (bloques, suelo, tuberias)..."""
        nivel = NIVEL_1_1
        ancho_tiles = self.game.TOTAL_NIVEL_COLUMNAS
        alto_tiles = len(nivel) // ancho_tiles

        mario_rect = self.rect
        # mario_rect = self.hitbox

        # Determinar el área de tiles a revisar cerca de Mario
        margen_tiles = 2  # chequeamos un margen alrededor de Mario

        # Calculamos los rangos de los bucles for (checkeando solo cercanos, NO todo el nivel):
        col_inicio = max((self.rect.left + self.game.scroll_x) // self.TX - margen_tiles, 0)
        col_fin = min((self.rect.right + self.game.scroll_x) // self.TX + margen_tiles, ancho_tiles)

        fila_inicio = max(self.rect.top // self.TY - margen_tiles, 0)
        fila_fin = min(self.rect.bottom // self.TY + margen_tiles, alto_tiles)

        for fila in range(int(fila_inicio), int(fila_fin)):
            for col in range(int(col_inicio), int(col_fin)):
                # Obtenemos el indice y el valor:
                index = fila * ancho_tiles + col

                if index >= len(nivel):
                    continue

                tile_id = nivel[index]

                # Averiguamos si el número de tile (id), está en la lista 'solidos':
                if tile_id in self.game.TILES_SOLIDOS:
                    tile_rect = pygame.Rect(col * self.TX - self.game.scroll_x, fila * self.TY, self.TX, self.TY)

                    if mario_rect.colliderect(tile_rect):
                        self.resolver_colision(tile_rect, hor_ver, tile_id, index)
    

    




    def resolver_colision(self, tile_rect, hor_ver, tile_id, index):
        # Acciones dependiendo de donde colisionemos (VERTICAL)
        if hor_ver == self.DIRECC_VERTICAL:
            if self.vel_y > 0:  # cayendo
                if self.rect.bottom > tile_rect.top and self.rect.top < tile_rect.top and abs(
                    self.rect.centerx - tile_rect.centerx) < self.TX - (self.game.ESCALA * 3):
                
                    self.vel_y = 0
                    self.rect.bottom = tile_rect.top
                    self.en_suelo = True
                    self.saltando = False

            elif self.vel_y < 0:  # subiendo
                if self.rect.top < tile_rect.bottom and self.rect.bottom > tile_rect.bottom and abs(
                    self.rect.centerx - tile_rect.centerx) < self.TX - (self.game.ESCALA * 3):
                
                    self.vel_y = 0
                    self.rect.top = tile_rect.bottom
                    # ------------------------------------------------------------------------
                    #   1929, 1986, 1169 = seta | 2002 = monedas bucle | 2009 vida-extra
                    # ------------------------------------------------------------------------
                    # Check si es una interrogacion (instanciar-moneda, seta, estrella, etc.):
                    if tile_id == 14:
                        if index == 1929 or index == 1986 or index == 1169:
                            if not index in SetaItem.ARRAY_DESACTIVADAS:
                                self.game.instanciar_seta(index, tile_rect.left, tile_rect.top - self.TY, False)
                        
                        elif not index in Moneda.ARRAY_DESACTIVADAS:
                            self.game.instanciar_moneda(index, tile_rect.left, tile_rect.top - self.TY, False)
                    
                    elif tile_id == 15:
                        if index == 2002:
                            self.game.instanciar_moneda(index, tile_rect.left, tile_rect.top - self.TY, False)
                        elif index == 2009:
                            self.game.instanciar_estrella(index, tile_rect.left, tile_rect.top - self.TY, False)
        
        # Acciones dependiendo de donde colisionemos (HORIZONTAL)
        elif hor_ver == self.DIRECC_HORIZONTAL:
            if self.acc > 0:  # derecha
                if self.rect.right > tile_rect.left and self.rect.left < tile_rect.left:
                    self.acc = 0

            elif self.acc < 0:  # izquierda
                if self.rect.left < tile_rect.right and self.rect.right > tile_rect.right:
                    self.acc = 0
    

    

    









    def actualizar_animacion(self):
        if self.game.estado_juego["transicion_vida_menos"]:
            self.image = self.lista_imagenes[8]
            return
        
        if self.game.estado_juego["transicion_nivel_superado"]:
            ahora = pygame.time.get_ticks()

            if ahora - self.ultimo_update > self.VEL_FRAMES_ANIMA:
                self.ultimo_update = ahora
                self.anim_index += 1

                if self.anim_index >= 8:
                    self.anim_index = 6
                
                self.image = self.lista_imagenes[self.anim_index]
                self.image = pygame.transform.flip(self.image, False, False)
            return
        
        # ANIMACION SALTANDO:
        if self.saltando:
            self.image = self.lista_imagenes[5]
            self.image = pygame.transform.flip(self.image, self.flip, False)
            return
        
        # ANIMACION EN-JUEGO (NORMAL):
        ahora = pygame.time.get_ticks()

        if ahora - self.ultimo_update > self.VEL_FRAMES_ANIMA:
            self.ultimo_update = ahora
            self.anim_index += 1

            if self.anim_index >= self.rango_animacion[1]:
                self.anim_index = self.rango_animacion[0]
            
            # Si va muy lento (cerca de 0), entonces 'animacion parado'[0]:
            if -0.01 <= self.acc <= 0.01:
                self.image = self.lista_imagenes[0]
                self.image = pygame.transform.flip(self.image, self.flip, False)
            else:
                # Si no, cambia la secuencia de animacion de forma normal:
                self.image = self.lista_imagenes[self.anim_index]
                self.image = pygame.transform.flip(self.image, self.flip, False)
    











    def andar_hacia_castillo(self):
        # Primero checkeamos si Mario ha llegado a la puerta del castillo (pos -> self.TX * 17.4):
        if self.rect.x < self.TX * 17.4:
            self.rect.x += self.game.ESCALA / 4
        
        # ... y cuando llegue... cambio a estado 'fireworks':
        if not self.game.estado_juego["transicion_fireworks"] and self.rect.x >= self.TX * 17.4:
            self.kill()
            self.game.resetear_estados_juego()
            self.game.estado_juego["transicion_fireworks"] = True
    









    def limites_mundo(self):
        """Checkea los limites izquierdo, derecho(bandera) y bajo(caer y vida menos)"""
        END_WORLD = self.game.END_WORLD_SCROLL[self.game.nivel - 1] * self.game.ESCALA

        if self.game.scroll_x <= 0:
            self.game.scroll_x = 0
        
        elif self.game.scroll_x >= END_WORLD:
            # self.game.scroll_x = END_WORLD
            self.game.resetear_estados_juego()
            self.game.estado_juego["transicion_nivel_superado"] = True
            self.game.sonidos.sonidos["musica_principal"].stop()
            self.game.sonidos.reproducir("level_up")
            # Instanciamos la BajadaBandera (desde game):
            self.game.nivel_superado()
        
        # Check-Limite-bajo (detecta si nos hemos caido):
        WORLD_LIMIT_BOTTOM = self.game.TILE_Y * self.game.FILAS
        
        if self.rect.top >= WORLD_LIMIT_BOTTOM:
            self.rect.top = WORLD_LIMIT_BOTTOM
            # self.game.resetear_estados_juego()
            # self.game.estado_juego["transicion_vida_menos"] = True
            self.game.vidas = 99
            self.game.new_game()
            print("vida-menos")



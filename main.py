import pygame
from funciones import *
from mario import Mario
from goomba import Goomba
from colisionadores_invisibles import ColisionadoresInvisibles
from bajada_bandera import BajadaBandera
from monedas import Moneda
from seta_item import SetaItem
from estrella import EstrellaItem
from textos import Textos
from sonidos import Sonidos



# ====================================================================================
#   main.py (modulo principal) ... clase principal --> class Game
#
# ------------------------------------------------------------------------------------
class Game:
    def __init__(self):
        pygame.init()

        self.program_running = True

        self.puntos = 0
        self.vidas = 4
        self.nivel = 1
        self.monedas = 0

        # Estados del juego
        self.estado_juego = {
            "menu_presentacion": True,
            "en_juego": False,
            "game_over": False,
            "transicion_vida_menos": False,
            "transicion_next_vida": False,
            "transicion_nivel_superado": False,
            "transicion_nivel_superado_entrar_castillo": False,
            "transicion_fireworks": False
        }

        # CONFIG del juego: (despues podemos crear un config.ini)
        # (para tener un archivo de config totalmente externo)
        self.ESCALA = 3
        self.TILE_X, self.TILE_Y = 16 * self.ESCALA, 16 * self.ESCALA
        self.FILAS = 15
        self.COLUMNAS = 16
        self.TOTAL_NIVEL_COLUMNAS = 212

        self.INI_POS_MARIO = (11, 12)

        # Respawn Mario (Inicio o mitad de pantalla):
        self.scroll_x_backup = 0
        
        self.FPS = 70
        self.GRAVEDAD = 1.0

        self.CHEAT_ESTRELLA = False

        self.AZUL_CELESTE = (100, 170, 180)
        self.BLANCO_MARCADORES = (248, 248, 148)
        self.MARRON_TITULO = (136, 78, 21)

        # Crear ventana grafica y ciclos de reloj (FPS):
        self.pantalla = pygame.display.set_mode(((self.TILE_X * self.COLUMNAS) * 1.5, self.TILE_Y * self.FILAS))
        self.reloj = pygame.time.Clock()

        # Inicializar listas con sprites
        self.listas_sprites = {
            "all_sprites": pygame.sprite.Group(),
            "mario": pygame.sprite.Group(),
            "enemigos": pygame.sprite.Group(),
            "bandera": pygame.sprite.Group(),
            "escenario": pygame.sprite.Group(),
            "textos": pygame.sprite.Group(),
        }

        self.array_goombas = [
            (24, 12),
            (50, 12), (52, 12),
            (83, 1), (85, 1),
            (98, 12), (100, 12),
            (112, 12), (114, 12),
            (124, 12), (126, 12),
            (130, 12), (132, 12),
            (173, 12), (175, 12)
        ]

        # Textos Presentación:
        self.texto_pulse_enter = Textos(self, " Pulse ENTER para comenzar ", 48, self.pantalla.get_width() / 2, self.pantalla.get_height() / 1.3, self.BLANCO_MARCADORES)
        self.listas_sprites["textos"].add(self.texto_pulse_enter)

    # Título eliminado: ya no se crea `texto_titulo` para no mostrar "Mario Clon"

        # Obtenemos el diccionario con todas las referencias de los tipos de TILEs a dibujar:
        self.num_tile = obtener_diccionario_tiles(self)
        self.TILES_SOLIDOS = [14, 15, 16, 21, 22, 27, 28, 40, 41]
        self.END_WORLD_SCROLL = [2985]  # Longitud del scroll-nivel(1-1)

        # Lista de colisionadores-invisibles:
        self.lista_triggers = []

        # Creamos unos bloques (limite-izquierdo-nivel):
        img_bloque = pygame.image.load('assets/img/smb-block-piramide.png').convert()
        self.img_bloques_iniciales = pygame.transform.scale(img_bloque,
            (img_bloque.get_width() * self.ESCALA, img_bloque.get_height() * self.ESCALA))

        # Inicializacion/Reset del scroll:
        self.scroll_x = 0

        # Cargar sonidos:
        self.sonidos = Sonidos()
    
    



    





    def obtener_grafico(self, nombreArchivo):
        try:
            img = pygame.image.load(f"assets/img/{nombreArchivo}").convert()
            dim_img = check_excepciones(nombreArchivo, img)
            escalaX, escalaY = dim_img[0] * self.ESCALA, dim_img[1] * self.ESCALA
            image = pygame.transform.scale(img, (escalaX, escalaY))
            image.set_colorkey(get_colorkey(nombreArchivo))
            rect = image.get_rect()
            return (image, rect)
        
        except pygame.error as e:
            print(f"*** Error cargando imagen: {e} ***")
            return None, None
    
    



    



    def vaciar_listas(self):
        """Vaciar todas las listas de sprites."""
        for grupo in self.listas_sprites.values():
            grupo.empty()
    






    def resetear_estados_juego(self):
        self.estado_juego = {clave: False for clave in self.estado_juego}
    
    





    def new_game(self):
        """Preparar un nuevo nivel o juego o tambien rejugar cuando vida-menos"""
        self.vaciar_listas()
        correcciones_array_tiles(self)
        self.instanciar_objetos()
        self.instanciar_textos_iniciales()
        self.sonidos.reproducir("musica_principal")
    










    def instanciar_objetos(self):
        """Instanciar/re-instanciar Mario, enemigos, etc..."""

        if self.vidas < 1:
            ir_gameover(self)
            return
        
        MIDDLE_WORLD = (self.END_WORLD_SCROLL[self.nivel - 1] * self.ESCALA) / 2
        self.scroll_x = 0 if self.scroll_x_backup < MIDDLE_WORLD else MIDDLE_WORLD
        
        # Instanciar Mario:
        self.mario = Mario(self, self.INI_POS_MARIO[0], self.INI_POS_MARIO[1])
        self.listas_sprites["mario"].add(self.mario)
        # self.listas_sprites["all_sprites"].add(self.mario)

        # Instanciar Goombas:
        for i in range(len(self.array_goombas)):
            ini_x, ini_y = self.array_goombas[i][0], self.array_goombas[i][1]

            goomba = Goomba(self, ini_x, ini_y)
            # self.listas_sprites["all_sprites"].add(goomba)
            self.listas_sprites["enemigos"].add(goomba)
        
        # Instanciar Triggers-invisibles:
        self.lista_triggers = ColisionadoresInvisibles(self, self.nivel)

        # Instanciar bandera-estatica:
        bajada_bandera = BajadaBandera(self, self.nivel, con_bajada=False)
        self.listas_sprites["bandera"].add(bajada_bandera)

    

    








    def instanciar_moneda(self, index, x, y, multiplyByTile):
        moneda = Moneda(self, index, x, y, multiplyByTile)
        self.listas_sprites["all_sprites"].add(moneda)
    








    def instanciar_seta(self, index, x, y, multiplyByTile, extra=False):
        seta = SetaItem(self, index, x, y, multiplyByTile, extra=extra)
        self.listas_sprites["all_sprites"].add(seta)
    







    
    def instanciar_estrella(self, index, x, y, multiplyByTile):
        estrella = EstrellaItem(self, index, x, y, multiplyByTile)
        self.listas_sprites["all_sprites"].add(estrella)

    








    
    def instanciar_textos_iniciales(self):
        """Instanciar todos los textos relativos a los marcadores"""
        instanciar_textos_marcadores(self)

    











    def nivel_superado(self):
        bajada_bandera = BajadaBandera(self, self.nivel)
        self.listas_sprites["bandera"].add(bajada_bandera)
    
    












    def update(self):
        """Funcion encargada de actualizar todo (bucle_principal) """
        pygame.display.set_caption(str(int(self.reloj.get_fps())))

        # Recorremos todas las listas_sprites y las actualizamos:
        for lista in self.listas_sprites.values():
            lista.update()
        
        pygame.display.flip()
        self.reloj.tick(self.FPS) # fps
    

    
    

    



    def draw(self):
        """Funcion encargada de dibujar todo (bucle_principal) """
        self.pantalla.fill(self.AZUL_CELESTE)

        draw_tilemap(self)

        for sprite in self.listas_sprites["all_sprites"]:
            self.pantalla.blit(sprite.image, (sprite.rect.x - self.scroll_x, sprite.rect.y))
        
        if self.estado_juego["transicion_next_vida"] and self.vidas > 0:
            pygame.draw.rect(self.pantalla, (0, 5, 20), ((self.pantalla.get_width() / 2) - 200, (self.pantalla.get_height() / 2) - 90, 370, 180), border_radius=6)

        self.listas_sprites["mario"].draw(self.pantalla)

        for enemigo in self.listas_sprites["enemigos"]:
            self.pantalla.blit(enemigo.image, (enemigo.rect.x - self.scroll_x, enemigo.rect.y))
        
        for sprite in self.listas_sprites["bandera"]:
            self.pantalla.blit(sprite.image, (sprite.rect.x - self.scroll_x, sprite.rect.y))
        
        dibujar_bloques_limite_izquierdo_nivel(self)

        self.listas_sprites["textos"].draw(self.pantalla)

        #draw_rect_for_debug(self)
    










    def check_event(self):
        """Funcion encargada de gestionar eventos (bucle_principal) """
        eventos_main(self)
    

    
        
    





    def bucle_principal(self):
        """bucle_principal del juego """
        while self.program_running:
            self.check_event()
            self.update()
            self.draw()


if __name__ == '__main__':
    game = Game()
    game.bucle_principal()


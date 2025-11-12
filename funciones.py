import pygame
import sys
from textos import Textos
from monedas import Moneda
from marioniveles import NIVEL_1_1


# ====================================================================================
#   funciones.py (modulo de funciones auxiliares) 
#
# ------------------------------------------------------------------------------------
def obtener_diccionario_tiles(game):
    # Al contexto que recibimos como parametro lo llamamos 'game':

    return {
        1: None,
        2: game.obtener_grafico("smb-nube-2.png"),
        3: game.obtener_grafico("smb-nube-3.png"),
        4: game.obtener_grafico("smb-nube-4.png"),
        5: game.obtener_grafico("smb-mastil-bola.png"),
        6: game.obtener_grafico("smb-nube-6.png"),
        7: game.obtener_grafico("smb-nube-7.png"),
        8: game.obtener_grafico("smb-nube-8.png"),
        9: game.obtener_grafico("smb-mastil-bandera2.png"),
        10: game.obtener_grafico("smb-mastil-bandera1.png"),
        11: None,
        12: None,
        13: game.obtener_grafico("smb-mastil-1.png"),
        14: game.obtener_grafico("smb-interrogacion.png"),
        15: game.obtener_grafico("smb-block-ladrillo.png"),
        16: game.obtener_grafico("smb-block-piramide.png"),
        17: game.obtener_grafico("smb-mastil-2.png"),
        18: None,
        19: None,
        20: game.obtener_grafico("smb-castillo-20.png"),
        21: game.obtener_grafico("smb-tuberia-arriba-iz.png"),
        22: game.obtener_grafico("smb-tuberia-arriba-de.png"),
        23: game.obtener_grafico("smb-castillo-ventana-de.png"),
        24: game.obtener_grafico("smb-castillo-block-ladrillos.png"),
        25: game.obtener_grafico("smb-castillo-ventana-iz.png"),
        26: game.obtener_grafico("smb-hierba-26.png"),
        27: game.obtener_grafico("smb-tuberia-abajo-iz.png"),
        28: game.obtener_grafico("smb-tuberia-abajo-de.png"),
        29: game.obtener_grafico("smb-castillo-29.png"),
        30: game.obtener_grafico("smb-monticulo-iz.png"),
        31: game.obtener_grafico("smb-monticulo-centro.png"),
        32: game.obtener_grafico("smb-monticulo-de.png"),
        33: game.obtener_grafico("smb-castillo-33.png"),
        34: game.obtener_grafico("smb-monticulo-34.png"),
        35: game.obtener_grafico("smb-monticulo-35.png"),
        36: game.obtener_grafico("smb-hierba-36.png"),
        37: game.obtener_grafico("smb-hierba-37.png"),
        38: game.obtener_grafico("smb-hierba-38.png"),
        39: game.obtener_grafico("smb-castillo-39.png"),
        40: game.obtener_grafico("smb-suelo.png"),
        41: game.obtener_grafico("smb-block-desactivado.png"),
    }








def draw_tilemap_SIN_scroll(context):
    """NO USADA (Solo dibuja simple, NO esta implementado el scroll)"""
    FILAS = 15
    COLUMNAS = 212

    for y in range(FILAS):
        for x in range(COLUMNAS):
            index = y * COLUMNAS + x
            tile = NIVEL_1_1[index]

            if context.num_tile[tile] != None:
                context.pantalla.blit(context.num_tile[tile][0], (x * 16, y * 16))










def correcciones_array_tiles(context):
    for index in range(len(NIVEL_1_1)):
        if index == 2002 or index == 2009:
            NIVEL_1_1[index] = 15 # sustituirlos a bloques-ladrillos
        
        if NIVEL_1_1[index] == 9:
            NIVEL_1_1[index] = 1 # sustituirlos a cielo-azul
        
        if NIVEL_1_1[index] == 10:
            NIVEL_1_1[index] = 17 # sustituirlos a mastil












def draw_tilemap(game):
        # Al contexto que recibimos como parametro lo llamamos 'game':
        tiles_en_pantalla_x = game.pantalla.get_width() // game.TILE_X
        start_tile_x = int(game.scroll_x // game.TILE_X)

        for y in range(game.FILAS):
            for x in range(tiles_en_pantalla_x + 1):  # +1 para cubrir borde derecho
                tile_index = y * game.TOTAL_NIVEL_COLUMNAS + (start_tile_x + x)

                if tile_index >= len(NIVEL_1_1):
                    continue  # fuera del mapa

                tile = NIVEL_1_1[tile_index]

                if game.num_tile[tile] != None:
                    # Calcula posición en pantalla relativa al scroll
                    pantalla_x = x * game.TILE_X - (game.scroll_x % game.TILE_X)
                    pantalla_y = y * game.TILE_Y
                    game.pantalla.blit(game.num_tile[tile][0], (pantalla_x, pantalla_y))














def manejar_colisiones_obstaculos(context, direccion):
        """Checkeamos los tiles del escenario que son 'solidos' (bloques, suelo, tuberias)"""
        nivel = NIVEL_1_1
        ancho_tiles = context.game.TOTAL_NIVEL_COLUMNAS

        # Posición del goomba en tiles
        col_inicio = max(0, context.rect.left // context.TX - 1)
        col_fin = min(context.game.TOTAL_NIVEL_COLUMNAS, context.rect.right // context.TX + 2)
        fila_inicio = max(0, context.rect.top // context.TX - 1)
        fila_fin = min(context.game.FILAS, context.rect.bottom // context.TX + 2)

        for fila in range(fila_inicio, fila_fin):
            for col in range(col_inicio, col_fin):
                # Obtenemos en el indice y el valor:
                index = fila * ancho_tiles + col

                if index >= len(nivel):
                    continue

                tile_id = nivel[index]

                # Seleccionamos SOLO los 'tiles SOLIDOS':
                if tile_id in context.game.TILES_SOLIDOS:
                    tile_rect = pygame.Rect(col * context.TX, fila * context.TX, context.TX, context.TX)

                    if context.rect.colliderect(tile_rect):
                        if direccion == context.DIRECC_HORIZONTAL:
                            if context.vel_x > 0:  # Va a la derecha
                                context.rect.right = tile_rect.left
                                context.vel_x *= -1
                            
                            elif context.vel_x < 0:  # Va a la izquierda
                                context.rect.left = tile_rect.right
                                context.vel_x *= -1

                        elif direccion == context.DIRECC_VERTICAL:
                            if context.vel_y > 0:  # Cayendo
                                context.rect.bottom = tile_rect.top
                                context.vel_y = 0
                                context.en_suelo = True














def dibujar_bloques_limite_izquierdo_nivel(context):
    """Dibujamos un bloques a modo de LIMITE-IZQUIERDO, (7, 13) = 6 bloques de alto"""
    for i in range(7, 13):
        context.pantalla.blit(context.img_bloques_iniciales, (context.TILE_X * 10 - context.scroll_x, context.TILE_Y * i))










def draw_rect_for_debug(context):
    """Dibujar rectangulos (a modo debug)"""
    if context.estado_juego["en_juego"]:
        pygame.draw.rect(context.pantalla, (128, 12, 10), context.mario.rect, 2)
        
        for col_inv in context.lista_triggers.TRIGGERS:
            pygame.draw.rect(context.pantalla, (200, 40, 0), (col_inv.x - context.scroll_x, col_inv.y, col_inv.width, col_inv.height))









def get_colorkey(nombreArchivo):
    """Obtener la transparencia segun que archivo sea"""
    if nombreArchivo.startswith("goomba") or nombreArchivo.startswith("coin"):
        return (100, 170, 180)
    
    if nombreArchivo.startswith("smb-seta"):
        return (104, 136, 255)
    
    return (255, 255, 255)








def check_excepciones(nombreArchivo, img):
    """Archivos graficos con unas dimensiones diferentes a 16x16"""
    if nombreArchivo.startswith("coin"):
        return (img.get_width() // 2, img.get_height() // 2)
    
    return (img.get_width(), img.get_height())










def ir_gameover(context):
    pass








def instanciar_textos_marcadores(context):
    """Instanciamos todos los textos relativos a los marcadores"""
    COOR_X = [10, 2.8, 1.6, 1.15]
    COOR_Y = [25, 78]

    texto_score = Textos(context, " Score ", 48, context.pantalla.get_width() / COOR_X[0], COOR_Y[0], context.BLANCO_MARCADORES, negrita=True)
    context.listas_sprites["textos"].add(texto_score)

    texto_world = Textos(context, " World ", 48, context.pantalla.get_width() / COOR_X[2], COOR_Y[0], context.BLANCO_MARCADORES, negrita=True)
    context.listas_sprites["textos"].add(texto_world)

    texto_time = Textos(context, " Time ", 48, context.pantalla.get_width() / COOR_X[3], COOR_Y[0], context.BLANCO_MARCADORES, negrita=True)
    context.listas_sprites["textos"].add(texto_time)

    texto_puntos = Textos(context, f"{context.puntos}", 48, context.pantalla.get_width() / COOR_X[0], COOR_Y[1], context.BLANCO_MARCADORES, negrita=True, tipo="dinamico_puntos")
    context.listas_sprites["textos"].add(texto_puntos)

    monedasNum = Textos(context, f"x {context.monedas}", 48, context.pantalla.get_width() / COOR_X[1], COOR_Y[1], context.BLANCO_MARCADORES, negrita=True, tipo="dinamico_monedas")
    context.listas_sprites["textos"].add(monedasNum)

    texto_nivel = Textos(context, f"1-{context.nivel}", 48, context.pantalla.get_width() / COOR_X[2], COOR_Y[1], context.BLANCO_MARCADORES, negrita=True)
    context.listas_sprites["textos"].add(texto_nivel)

    texto_timeNum = Textos(context, "0", 48, context.pantalla.get_width() / COOR_X[3], COOR_Y[1], context.BLANCO_MARCADORES, negrita=True)
    context.listas_sprites["textos"].add(texto_timeNum)

    coin_sprite = Moneda(context, None, (context.pantalla.get_width() / COOR_X[1]) - 24 * context.ESCALA, COOR_Y[1], False, True)
    context.listas_sprites["textos"].add(coin_sprite)









def eventos_main(context):
    """Funcion encargada de gestionar eventos (bucle_principal) """
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            context.program_running = False
            pygame.quit()
            sys.exit()
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                context.program_running = False
                pygame.quit()
                sys.exit()
        
            if event.key == pygame.K_RETURN and context.estado_juego["menu_presentacion"]:
                pygame.mixer.music.stop()
                context.resetear_estados_juego()
                context.estado_juego["en_juego"] = True

                if context.vidas <= 0:
                    context.vidas = 3
                    context.puntos = 0
                    context.nivel = 1
                    context.monedas = 0
                
                # ************* Comenzar partida (Pulsando ENTER) ***************
                context.new_game()






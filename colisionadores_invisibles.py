import pygame

# ========================================================================
#   Colisionadores_invisibles.py (modulo class Colisionadores-invisibles)
#   
#   < Crear colisionadores invisibles (triggers) >
#   
# -----------------------------------------------------------------------
class ColisionadoresInvisibles:
    COORDENADAS_XY = [
        [(10, 12), (69, 12), (70, 12), (86, 12), (88, 12)],#  Nivel 1-1 (etc...)
    ]

    def __init__(self, game, nivel):
        self.game = game
        self.TX = self.game.TILE_X
        self.TY = self.game.TILE_Y
        self.nivel = nivel

        # Llamamos 'TRIGGERS' a la lista de colisionadores-invisibles:
        self.TRIGGERS = []
        self.crear_lista_colisionadores_invisibles()
    





    def crear_lista_colisionadores_invisibles(self):
        """Creamos los rectangulos (a modo de area de colision invisible)"""
        colisionadores_nivel = ColisionadoresInvisibles.COORDENADAS_XY[self.nivel - 1]

        for coorXY in colisionadores_nivel:
            x, y = coorXY[0], coorXY[1]

            self.TRIGGERS.append(pygame.Rect(x * self.TX, y * self.TY, self.TX, self.TY))



# Kart-Engine v2.3

"""Conversion d'une image de circuit en matrice d'ID de tuiles.

La matrice est générée à chaque lancement du jeu, à partir de l'image choisie.
"""

import os
import pygame
from constants import GRID_COLS, GRID_ROWS, TILE_SIZE

# Couleurs de référence des différents terrains
references = [
    (48, 48, 48),    # 0 : Route
    (0, 255, 0),     # 1 : Herbe
    (127, 51, 0),    # 2 : Mur
    (0, 255, 255),   # 3 : Glace
    (197, 139, 67),  # 4 : Terre
    (16, 16, 37)     # 5 : Vide
]


def convert_track(chosen_track_path: str) -> list[list[int]]:
    """Convertit une image de circuit en matrice d'ID de tuiles.

    L'image est redimensionnée à la taille de la fenêtre
    (GRID_COLS * TILE_SIZE par GRID_ROWS * TILE_SIZE).

    Pour chaque tuile, la couleur moyenne (r, g, b) est comparée
    aux couleurs de référence par somme des erreurs au carré.

    Args:
        chosen_track_path: chemin de l'image du circuit (PNG 24 ou 32 bits).

    Returns:
        Matrice de GRID_ROWS lignes et GRID_COLS colonnes.
        IDs :
        0 = route
        1 = herbe
        2 = mur
        3 = glace
        4 = terre
        5 = vide
    """

    image = pygame.image.load(chosen_track_path)

    resized = pygame.transform.smoothscale(
        image,
        (GRID_COLS * TILE_SIZE, GRID_ROWS * TILE_SIZE)
    )

    matrix = []

    for row in range(GRID_ROWS):
        matrix_row = []

        for col in range(GRID_COLS):
            total_r = 0
            total_g = 0
            total_b = 0

            for y in range(row * TILE_SIZE, (row + 1) * TILE_SIZE):
                for x in range(col * TILE_SIZE, (col + 1) * TILE_SIZE):

                    r, g, b = resized.get_at((x, y))[:3]

                    total_r += r
                    total_g += g
                    total_b += b

            # Calcul de la couleur moyenne de la tuile
            nb_pixels = TILE_SIZE * TILE_SIZE

            average_color = [
                total_r // nb_pixels,
                total_g // nb_pixels,
                total_b // nb_pixels
            ]

            # Recherche de la couleur de référence la plus proche
            best_match_id = 0
            best_error = float("inf")

            for i in range(len(references)):

                r, g, b = references[i]

                error_red = (r - average_color[0]) ** 2
                error_green = (g - average_color[1]) ** 2
                error_blue = (b - average_color[2]) ** 2

                error_tot = error_red + error_green + error_blue

                if error_tot < best_error:
                    best_match_id = i
                    best_error = error_tot

            matrix_row.append(best_match_id)

        matrix.append(matrix_row)

    return matrix


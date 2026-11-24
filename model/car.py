import pygame
import math as m
from constants import (
    CAR_ACCELERATION, CAR_ANGLE, CAR_WIDTH, CAR_HEIGHT, MAX_SPEED, TILE_SIZE, FPS, TRACTION_COEFF, DRIFT_COEFF
)
from road_tile import RoadTile


class Car:
    """
    Représente une voiture d'un joueur
    
    Attributes:
        x:float --> position selon l'axe des x (quelle colonne) de la voiture
        y:float --> position selon l'axe des y (quelle ligne) de la voiture
        speed:float --> la vitesse de la voiture
        angle:float --> l'angle que fait la voiture avec l'horizontal dans le sens trigonométrique
        sprite:pygame.Surface --> le visuel de la voiture
    """

    def __init__(self, start_col: int, start_row: int):
        """
        Initialisation de la voiture
        
        Args :
            start_col:int --> la colonne de départ de la voiture
            start_row:int --> la ligne de départ de la voiture
        """
        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2
        self.speed: float = 0.0
        self.angle: float = 0.0
        self.sprite = self.build_sprite()

    def accelerate(self) -> None:
        """
        Met à jour la vitesse de la voiture après accélération 
        en appuyant sur la touche du clavier correspondante
        """
        self.speed += CAR_ACCELERATION if self.speed + CAR_ACCELERATION <= MAX_SPEED else 0#est positif
    #à faire : toutes les autres actions
    
    def decelerate(self) -> None :
        """
        Met à jour la vitesse de la voiture après décélération
        en appuyant sur la touche de clavier correspondante
        """
        self.speed -= CAR_ACCELERATION if self.speed - CAR_ACCELERATION > -MAX_SPEED else 0
    
    def turn_left(self) -> None :
        """
        Met à jour l'angle de la voiture quand le joueur tourne à gauche
        """
        self.angle += CAR_ANGLE
    
    def turn_right(self) -> None :
        """
        Met à jour l'angle de la voiture quand le joueur tourne à droite
        """
        self.angle -= CAR_ANGLE

    def update_position(self) -> None:
        """
        Met à jour la position de la voiture à partir de sa vitesse
        """
        #à faire : le dérapage
        tile = self.model.road_tile
        ground_type = tile.get_ground_type()
        friction = TRACTION_COEFF[ground_type]
        drift = DRIFT_COEFF[ground_type]#needs previous measure of angle??
        #plus le frottement est grand, moins on avance
        self.x += m.cos(self.angle)*self.speed*(1-friction)/FPS
        self.y += m.sin(self.angle)*self.speed*(1-friction)/FPS

    def build_sprite(self) -> pygame.Surface:
        """
        Construit le visuel de la voiture
        
        Returns :
            pygame.Surface --> Une surface de pygame représentant la voiture
        """
        #à faire : un joli visuel
        surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(surf, (255, 0, 0), (0, 0, CAR_WIDTH,CAR_HEIGHT), border_radius=5)
        return surf

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        """
        Oriente la voiture selon son angle (défini dans l'initialisation)
        
        Returns :
            pygame.Surface --> surface pygame représentant la voiture orientée selon son angle
            pygame.Rect --> la place dans le damier du jeu que la voiture occupe
        """
        #à voit si la voiture est un rectangle ou pas
        rotated = pygame.transform.rotate(self.sprite, -self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect
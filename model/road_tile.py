import pygame
from constants import TILE_SIZE, GROUND_TYPES


class RoadTile:
    """
    Représente une case du circuit
    
    Attributes :
        col:int --> la colonne dans le damier du circuit de la case
        row:int --> la ligne dans le damier du cricuit de la case
        type:str --> type de terrain, doit être dans une liste de terrains
        sprite:pygame.Surface --> surface pygame représentant le visuel de la case
    """

    def __init__(self, col: int, row: int):
        """
        Initialisation de la case
        
        Args :
            col:int --> la coordonnée selon x de la case (sa colonne)
            row:int --> la coordonnée selon y de la case (sa ligne)
        """
        #à faire : vérifier que les ligne et colonne ne dépasse pas la fenêtre de jeu
        self.col = col
        self.row = row
        self.ground_type: str | None = None
        self.sprite: pygame.Surface | None = None#sert pour les cases vides, hors du circuit, hors de la fenêtre?

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        """
        Détermine le visuel (le terrain, éventuellement les objets) de la case 
        afin de déterminer les effets du terrain sur la voiture
        
        Args :
            tile_size:int --> la taille d'un côté de la case, carrée
            
        Returns :
            pygame.Surface --> le visuel de la case
        """
        #à faire : définir des terrains, ajouter un argument pour le type de terrain
        # les frottements, le dérapage
        if self.sprite and self.sprite.get_width() == tile_size:
            return self.sprite
        surface = pygame.Surface((tile_size, tile_size))
        surface.fill((80, 80, 90))
        pygame.draw.rect(surface, (60, 60, 70), surface.get_rect(), 2)

        self.sprite = surface
        return self.sprite
    
    #à faire : def get_ground_type(self, tile_size:int = TILE_SIZE) --> str
    #return une chaine de caractères correspondants à un type de terrain (dans GROUND_TYPE)
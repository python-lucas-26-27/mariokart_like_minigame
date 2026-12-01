import pygame
from constants import TILE_SIZE, GROUND_TYPES, TRACTION_COEFF, FRICTION_COEFFS, DRIFT_COEFF
from tools.track_converter import references


class RoadTile:
    """Représente une case du circuit."""

    def __init__(self, col: int, row: int, road_type: int):
        self.col = col
        self.row = row
        self.road_type = road_type#dans terrains_classes : à vérifier ?
        self.sprite: pygame.Surface | None = None

        # Bloc éventuellement présent sur la case
        self.block = None
        terrain_class = TERRAIN_CLASSES[road_type] if road_type in TERRAIN_CLASSES.keys() else None
        self.terrain = terrain_class() if terrain_class else None

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        """Retourne la représentation graphique de la case."""
        if self.sprite and self.sprite.get_width() == tile_size:
            return self.sprite

        surface = pygame.Surface((tile_size, tile_size))
        surface.fill(references[self.road_type])

        r, g, b = references[self.road_type]

        pygame.draw.rect(
            surface,
            (max(0, r - 10), max(0, g - 10), max(0, b - 10)),
            surface.get_rect(),
            2
        )

        self.sprite = surface
        return self.sprite


class Terrain:
    """Classe parente des différents type de terrain"""

    def __init__(self, traction, drift, friction):
        self.traction = traction#=grip
        self.drift = drift
        self.friction = friction


class Asphalt(Terrain):
    """Terrain de route"""

    def __init__(self):
        #vérifier que lac lé est bien dans le dictionnaire
        super().__init__(traction=TRACTION_COEFF["route"], drift=DRIFT_COEFF["route"], friction=FRICTION_COEFFS["route"])


class Grass(Terrain):
    """Terrain d'herbe"""

    def __init__(self):
        super().__init__(traction=TRACTION_COEFF["herbe"], drift=DRIFT_COEFF["herbe"], friction=FRICTION_COEFFS["herbe"])


class Dirt(Terrain):
    """Terrain de terre"""

    def __init__(self):
        super().__init__(traction=TRACTION_COEFF["terre"], drift=DRIFT_COEFF["terre"], friction=FRICTION_COEFFS["terre"])


class Ice(Terrain):
    """Terrain de glace"""

    def __init__(self):
        super().__init__(traction=TRACTION_COEFF["glace"], drift=DRIFT_COEFF["glace"], friction=FRICTION_COEFFS["glace"])


class Void(Terrain):
    """Terrain vide entraînant une réinitialisation"""

    def __init__(self):
        super().__init__(traction=TRACTION_COEFF["vide"], drift=DRIFT_COEFF["vide"], friction=FRICTION_COEFFS["vide"])

class Wall(Terrain):
    """Mur"""
    
    def __init__(self):
        super().init(traction=TRACTION_COEFF["mur"], drift=DRIFT_COEFF["mur"], friction=FRICTION_COEFFS["mur"])

TERRAIN_CLASSES = { 0: Asphalt, 1: Grass, 2: Wall, 3: Ice, 4: Dirt, 5: Void}#Mur : collision à gérer séparément
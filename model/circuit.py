from model.road_tile import RoadTile
from constants import TILE_SIZE


class Circuit:
    """
    Représente un circuit
    
    Attributes :
        grid:list[list[RoadTile]] --> un damier d'instances de la classe RoadTile (voir road_tile.py)
        rows:int --> nombre de lignes
        cols:int --> nombre de colones
    """

    def __init__(self,  grid: list[list[RoadTile]]):
        """
        Initialisation du circuit
        
        Args :
            grid:list[list[RoadTile]] --> le visuel du circuit
        """
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0

    def get_tile(self, col: int, row: int) -> RoadTile | None:
        """
        Récupère la case voulue tant qu'elle est dans les limite de la grille définie
        
        Args :
            col:int --> la coordonnée selon x (la colone) de la case voulue
            row:int --> la coordonnée selon y (la ligne) de la case voulue
            
        Returns :
            RoadTile --> la case voulue si elle est dans la grille
            None --> si la case voulue n'est pas dans la grille du jeu
        """
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None

    def get_tile_at_pixel(self, px: float, py: float) -> RoadTile | None:
        """
        Récupère la case voulue si elle est dans la grille du jeu
        
        Args :
            px:float --> la coordonnée selon x (en pixel) d'un élément se trouvant dans la case voulue
            py:float --> la coordonnée selon y (en pixel) d'un élément se trouvant dans la case voulue
        
        Returns :
            RoadTile --> la case voulue si elle se trouve dans la grille du jeu
            None --> sinon
        """
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)
        return self.get_tile(col, row) if 0 <= row < self.rows and 0 <= col < self.cols else None

    def pixel_width(self) -> int:
        """
        La taille en pixels de la longueur de la grille (selon x)
        
        Returns :
            int --> la longueur voulue (en pixels)
        """
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        """
        La hauteur de la grille en pixels (selon y)
        
        Returns :
            int --> la hauteur voulue (en pixels)
        """
        return self.rows * TILE_SIZE

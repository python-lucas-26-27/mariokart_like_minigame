# Kart-Engine v2.3
from model.road_tile import RoadTile
from constants import TILE_SIZE
from model.block import Block, Checkpoint, FinishLine, Spawn, Boost


class Circuit:

    def __init__(self,  grid: list[list[RoadTile]]):
        """ Initialisation du circuit à partir de la grille 2D des tuiles """
        self.grid = grid
        self.rows = len(grid) # Nombre total de lignes
        self.cols = len(grid[0]) if grid else 0 # Nombre total de colonnes

    def get_tile(self, col: int, row: int) -> RoadTile | None:
        """ Récupération d'une tuile, va servir à déterminer l'interaction voiture / sol """

        # On vérifie si la tuile est bien dans la matrice 2D
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None 

    def get_tile_at_pixel(self, px: float, py: float) -> RoadTile | None:
        """ Permet de récupérer la tuile correspondant à une coordonnée (x,y) """

        # On recalcule la cooordonnée de la tuile
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)

        # On récupère la tuile associée à (x,y)
        return self.get_tile(col, row)

    def pixel_width(self) -> int:
        """ Calcule et retourne la largeur totale du circuit en pixels """
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        """ Calcule et retourne la hauteur totale du circuit en pixels """
        return self.rows * TILE_SIZE
    
    def get_start_positions(self):
        """Retourne les positions et angles de départ."""

        positions = {}

        for row in self.grid:
            for tile in row:
                if isinstance(tile.block, Spawn):
                    positions[tile.block.player_id] = (
                        (tile.col + 0.5) * TILE_SIZE,
                        (tile.row + 0.5) * TILE_SIZE,
                        tile.block.angle
                    )

        return positions

    def get_checkpoints(self):
        """Retourne les cases de chaque checkpoint."""

        checkpoints = {}

        for row in self.grid:
            for tile in row:

                if isinstance(tile.block, Checkpoint):

                    checkpoint_id = tile.block.checkpoint_id

                    if checkpoint_id not in checkpoints:
                        checkpoints[checkpoint_id] = []

                    checkpoints[checkpoint_id].append(
                        (tile.col, tile.row)
                    )

        return checkpoints

    def get_finish_line(self):
        """Retourne les cases de la ligne d'arrivée."""

        finish_tiles = []

        for row in self.grid:
            for tile in row:
                if isinstance(tile.block, FinishLine):
                    finish_tiles.append((tile.col, tile.row))

        
        return finish_tiles
    def set_block(self, col: int, row: int, block: Block) -> None:
        """Place un bloc sur une case du circuit."""

        tile = self.get_tile(col, row)

        if tile is None:
            raise ValueError("Position en dehors du circuit.")

        tile.block = block

    def set_block_area(self, col_start: int, row_start: int,
                       col_end: int, row_end: int,
                       block: Block) -> None:
        """Place un même bloc sur une zone rectangulaire."""

        if not (0 <= col_start <= col_end < self.cols
                and 0 <= row_start <= row_end < self.rows):
            raise ValueError("Zone de placement invalide.")

        for row in range(row_start, row_end + 1):
            for col in range(col_start, col_end + 1):
                self.set_block(col, row, block)
import json
from model.road_tile import RoadTile
from constants import TILE_SIZE
from model.block import Block, Checkpoint, FinishLine, Spawn, Boost
from model.block import( DirectionLock, BrakeLock, EngineCut, ResetBlock)


class Circuit:
    """
    Représente un circuit
    
    Attributes :
        grid:list[list[RoadTile]] --> un damier d'instances de la classe RoadTile (voir road_tile.py)
        rows:int --> nombre de lignes
        cols:int --> nombre de colones
        name:str --> nom du circuit
        laps:int --> nombre de tours à faire pour finir la partie
        item_box_positions:list[tuple(int,int)] --> liste des positions (colonne,ligne) des items
        checkpoint_areas:list[tuple(int,int)] --> liste des positions (colonne,ligne) des checkpoints
        finish_area: ? --> ?
        boost_area:list[tuple(int,int)] --> liste des positions (colonne, ligne) des boost
        special_area:list[tuple(int,int)] --> liste des positions (colonne, ligne) des items spéciaux
    """

    def __init__(self,  grid: list[list[RoadTile]], name:str):
        """
        Initialisation du circuit
        
        Parameters
        ---------------
        grid:list[list[RoadTile]] --> le visuel?? du circuit
        name:str --> le nom de fichier .png représentant le cicuit
        """
        self.grid = grid
        self.rows = len(grid) # Nombre total de lignes
        self.cols = len(grid[0]) if grid else 0 # Nombre total de colonnes
        self.name = name
        self.laps = 3
        self.item_box_positions = []
        self.checkpoint_areas = []
        self.finish_area = None
        self.boost_areas = []
        self.special_areas = []

    def get_tile(self, col: int, row: int) -> RoadTile | None:
        """
        Récupération d'une tuile
        
        Parameters
        -----------------
        col:int --> la colonne de la tuile à récupérer
        row:int --> la ligne de la tuile à récupérer
        
        Output
        -----------------
        RoadTile --> si la tuile est dans la grille du circuit
        None --> sinon
        """

        # On vérifie si la tuile est bien dans la matrice 2D
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None 

    def get_tile_at_pixel(self, px: float, py: float) -> RoadTile | None:
        """
        Récupère la case voulue tant qu'elle est dans les limite de la grille définie
        
        Parameters
        -----------------
        col:int --> la coordonnée selon x (la colone) en pixels de la case voulue
        row:int --> la coordonnée selon y (la ligne) en pixels de la case voulue
            
        Output
        -----------------
        RoadTile --> la case voulue si elle est dans la grille
        None --> si la case voulue n'est pas dans la grille du jeu
        """

        # On recalcule la cooordonnée de la tuile
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)

        # On récupère la tuile associée à (x,y)
        return self.get_tile(col, row)

    def pixel_width(self) -> int:
        """
        La taille en pixels de la longueur de la grille (selon x)
        
        Output
        --------------
        int --> la longueur voulue (en pixels)
        """
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        """
        La hauteur de la grille en pixels (selon y)
        
        Output
        --------------
        int --> la hauteur voulue (en pixels)
        """
        return self.rows * TILE_SIZE
    
    def get_start_positions(self):
        """
        Retourne les positions et angles de départ des voitures
        
        Output
        --------------
        dict[Car: tuple(int,int,float)] --> un dictionnaire mettant en correspondance une voiture
                                            avec sa position de départ, définie par 
                                            sa colonne, sa ligne, son angle
        """
        positions = {}

        for row in self.grid:
            for tile in row:
                if isinstance(tile.block, Spawn):#dans block.py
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

    def load_blocks(self, json_path: str) -> None:
        """Charge la configuration et les blocs du circuit."""

        with open(json_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        self.name = data["name"]
        self.laps = data["laps"]
        self.checkpoint_areas = data["checkpoints"]
        self.finish_area = data["finish_line"]["area"]
        self.boost_areas = data["boosts"]

        # Positions de départ
        for spawn in data["spawns"]:
            self.set_block(
                spawn["col"],
                spawn["row"],
                Spawn(spawn["player_id"], spawn["angle"])
            )

        # Points de passage
        for checkpoint in data["checkpoints"]:
            self.set_block_area(
                *checkpoint["area"],
                Checkpoint(checkpoint["id"])
            )

        # Ligne d'arrivée
        self.set_block_area(
            *data["finish_line"]["area"],
            FinishLine()
        )

        # Zones de boost
        for boost in data["boosts"]:
            self.set_block_area(
                *boost["area"],
                Boost(boost["multiplier"])
            )

        # Positions des cubes d'objets
        self.item_box_positions = [(item["x"], item["y"]) for item in data["item_boxes"]]
                
        # Association des effets aux classes correspondantes
        special_classes = {
            "direction_lock": DirectionLock,
            "brake_lock": BrakeLock,
            "engine_cut": EngineCut,
            "reset": ResetBlock
        }

        self.special_areas = data.get("special_blocks", [])

        for special in self.special_areas:
            block_class = special_classes[special["effect"]]

            self.set_block_area(
                *special["area"],
                block_class()
            )
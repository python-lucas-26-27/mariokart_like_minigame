<<<<<<< HEAD
from constants import GameState, GRID_ROWS, GRID_COLS
from model.car import Car
from model.circuit import Circuit
from model.road_tile import RoadTile

#à faire : 
# - Docstrings
# - gérer deux voitures (comprendre comment faire ??)
# - gérer plusieurs circuits ??
class GameModel:

    def __init__(self):
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.car: Car | None = None

    def load_circuit(self) -> None:
        grid = [[RoadTile(col=col_idx, row=row_idx)
                for row_idx in range(GRID_COLS)] for col_idx in range(GRID_ROWS)]
        self.circuit = Circuit(grid=grid)
        self.spawn_car()

    def spawn_car(self) -> None:
        self.car = Car(7, 1)

    def update(self) -> None:
        if self.state != GameState.RACING or self.circuit is None:
            return
        self.car.update_position()
=======
# Kart-Engine v2.3
import os
from constants import TILE_SIZE
from constants import GameState, GRID_ROWS, GRID_COLS,WINDOW_HEIGHT,WINDOW_WIDTH, DEFAULT_KEYBINDS
from model.car import Car
from model.player import Player
from model.circuit import Circuit
from model.road_tile import RoadTile
from model.menu import Menu, MainMenu, TrackMenu, PauseMenu, texture_path
from tools.track_converter import convert_track
from pygame.image import load
from pygame.transform import scale
from model.item import ItemBox



class GameModel:
    """ Représentation du modèle global du jeu """
    def __init__(self):
        """ Initialisation du modèle """
        self.state: str = GameState.MENU # Etat du jeu, menu par défaut
        self.circuit: Circuit | None = None # Référence vers le circuit actif
        self.players: list[Player] = [] # Joueurs de la course en cours
        #copie : modifier une touche ne doit pas modifier DEFAULT_KEYBINDS
        self.keybinds = [{action: list(keys) for action, keys in player_keys.items()} for player_keys in DEFAULT_KEYBINDS]
        self.items = [] # Liste des cubes présents sur la piste
        self.pending_track: str | None = None  #Circuit choisi, chargé pendant l'écran de chargement

        # Un menu par état qui en a un
        self.menus: dict[str, Menu] = {
            GameState.MENU: MainMenu(self),
            GameState.TRACK_SELECT: TrackMenu(self),
            GameState.PAUSE: PauseMenu(self),
        }

    def current_menu(self):
        """Menu de l'état courant, ou None """
        return self.menus.get(self.state)  #get renvoie None si l'état n'a pas de menu (ex : RACING)

    def change_state(self, new_state: str):
        """Change d'écran """
        self.state = new_state
        if new_state == GameState.PAUSE:  #La pause s'ouvre toujours sur "Reprendre"
            self.menus[GameState.PAUSE].selected = 0

    def prepare_race(self, track_path: str):
        """Retient le circuit choisi et passe à l'écran de chargement"""
        self.pending_track = track_path
        self.change_state(GameState.LOADING)

    def start_race(self):
        """Charge le circuit retenu et lance la course"""
        self.load_circuit(self.pending_track)
        self.change_state(GameState.RACING)

    def load_circuit(self, track_path: str) -> None:
        """ Charge et génère le circuit ainsi que les voitures """
        type_grid = convert_track(track_path)

        self.circuit_texture_render = load(texture_path(track_path)).convert_alpha()
        self.circuit_texture_render = scale(self.circuit_texture_render, (WINDOW_WIDTH,WINDOW_HEIGHT)) #Changements importans ici pour choisir la bonne track
        grid = [[RoadTile(col=col_idx, row=row_idx, road_type=type_grid[row_idx][col_idx])for col_idx in range(GRID_COLS)] for row_idx in range(GRID_ROWS)]
        self.circuit = Circuit(grid=grid)
        json_path = os.path.splitext(track_path)[0] + ".json"
        self.circuit.load_blocks(json_path)

        print("Circuit :", self.circuit.name)
        print("Nombre de tours :", self.circuit.laps)
        print("Checkpoints :", len(self.circuit.get_checkpoints()))
        print("Départs :", self.circuit.get_start_positions())
        print("Terrains du circuit :", self.count_terrains())
        self.spawn_players() # ici on modifie si on veut choisir le modele
        self.spawn_cubes()

    def spawn_players(self) -> None:
        """Fait apparaître les joueurs aux positions du circuit."""

        self.players = []
        positions = self.circuit.get_start_positions()

        for index in range(2):
            x, y, angle = positions[index + 1]

            col = int(x // TILE_SIZE)
            row = int(y // TILE_SIZE)
            

            car = Car(self.circuit, col, row, index, angle)
            self.players.append(Player(index, car))

    def spawn_cubes(self) -> None:
        """Place les cubes d'objets selon le circuit choisi."""

        self.items = [
            ItemBox(x, y)
            for x, y in self.circuit.item_box_positions
        ]
    def update(self, audio_controller=None) -> None:
        """ Fonction de mise à jour du jeu pendant la course """

        # Sécurité si le jeu n'est pas en cours de course ou si aucun circuit n'est chargé
        if self.state != GameState.RACING or self.circuit is None:
            return
        # Mise à jour de la position de la voiture et de ses propriétés internes
        for player in self.players:
            player.car.update_position()

        # Gestion des objets (réapparition + collisions)
        for item in self.items:
            # Vérifie si le délai de 3 secondes est écoulé pour faire réapparaître l'objet
            item.update()

            # Collision uniquement si l'objet est actif et qu'il touche la voiture
            for player in self.players:
                if item.is_active and player.car.get_rect().colliderect(item.rect):
                    item.collision(player, audio_controller)

    def use_item(self, player_index: int) -> None:
        """ Le joueur utilise son objet (à compléter avec les objets) """
        player = self.players[player_index]
        if player.item is None:
            return

    def count_terrains(self):
        """Compte le nombre de cases de chaque type de terrain."""
        if self.circuit is None:
            return {}

        counts = {
            "Route": 0,
            "Herbe": 0,
            "Mur": 0,
            "Glace": 0,
            "Terre": 0,
            "Vide": 0
        }

        terrain_names = [
            "Route", "Herbe", "Mur",
            "Glace", "Terre", "Vide"
        ]

        for row in self.circuit.grid:
            for tile in row:
                name = terrain_names[tile.road_type]
                counts[name] += 1

        return counts
>>>>>>> origin/driss-terrains

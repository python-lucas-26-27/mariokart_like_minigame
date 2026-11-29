from constants import GameState, GRID_ROWS, GRID_COLS, MAP_1, MAP_2
from model.car import Car
from model.circuit import Circuit
from model.road_tile import RoadTile
import pygame

#à faire : 
# - Docstrings
# - gérer deux voitures (comprendre comment faire ??)
# - gérer plusieurs circuits ??
class GameModel:
    """
    Représente la gestion d'une course : quel circuit on a choisi, quelle voiture, où elle commence, etc.
    
    Attributes :
        state:str --> La page du jeu à laquelle on se trouve : peut être "Menu", "Loading", "Pause", 
                        ou autres (voir constants.py classe GameState)
        circuit:Circuit --> le circuit choisi
        car:Car --> la voiture choisie
        keybinds: list[dict[pygame.key.keycode: str]] --> les touches allouées à chaque joueur pour jouer
    """

    def __init__(self):
        """
        Initialise une instance de la classe
        """
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.car: list[Car] | None = [None, None]#liste de deux voitures
        self.keybinds: list[dict[pygame.key.keycode: str]] = [MAP_1, MAP_2]

    def change_state(self,new_state:str) -> None:
        """
        Change l'état du jeu
        
        Args :
            new_state:str --> le nouvel état du jeu
        """
        self.state = new_state
    
    def load_circuit(self,circuit:str) -> None:
        """
        load le circuit choisi dans le menu
        
        Args :
            circuit:str --> le chemin vers le fichier .png représentant le circuit
        """
        #à faire : quel circuit se load, comment choisir ?
        grid = [[RoadTile(col=col_idx, row=row_idx)
                for row_idx in range(GRID_COLS)] for col_idx in range(GRID_ROWS)]
        self.circuit = Circuit(grid=grid)
        self.spawn_car()

    def spawn_car(self) -> None:
        """
        Met la voiture sur sa position de départ
        """
        self.car = Car(7, 1)

    def update(self) -> None:
        """
        Met à jour le jeu : la position des voitures si dans un circuit, menu? choix du circuit?
        """
        #à faire : menu ? choix du circuit ?
        if self.state != GameState.RACING or self.circuit is None:
            return
        for c in self.car :
            c.update_position()
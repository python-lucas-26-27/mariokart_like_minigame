from constants import GameState, GRID_ROWS, GRID_COLS, MAP_1, MAP_2
from model.car import Car
from model.circuit import Circuit
from model.road_tile import RoadTile
from model.menu import Menu, MainMenu, PauseMenu, TrackMenu
from tools.track_converter import convert_track
import pygame

class GameModel:
    """
    Représente la gestion d'une course : quel circuit on a choisi, quelle voiture, où elle commence, etc.
    
    Attributes
    ----------------
    state:str --> La page du jeu à laquelle on se trouve : peut être "Menu", "Loading", "Pause", 
                    ou autres (voir constants.py classe GameState)
    circuit:Circuit --> le circuit choisi
    car:Car --> la voiture choisie
    menu:Menu --> le menu actuel, peut être le principal si pas encore dans une partie, 
                le menu des choix de circuit, le menu de la partie,...
    keybinds: list[dict[pygame.key.keycode: str]] --> les touches allouées à chaque joueur pour jouer
    """

    def __init__(self):
        """
        Initialise une instance de la classe
        """
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.car: list[Car] | None = [None, None]#liste de deux voitures
        self.menu: Menu = MainMenu()
        self.keybinds: list[dict[pygame.key.key_code: str]] = [MAP_1, MAP_2]

    def change_state(self,new_state:str) -> None:
        """
        Change l'état du jeu
        
        Parameters
        ----------------
        new_state:str --> le nouvel état du jeu
        """
        self.state = new_state
        if new_state == GameState.PAUSE :
            self.menu = self.change_menu(PauseMenu)
        elif new_state == GameState.TRACK_SELECT :
            self.menu = self.change_menu(TrackMenu)
    
    def change_menu(self,new_menu:Menu) :
        """
        Change le menu de la fenêtre
        
        Parameters
        -------------
        new_menu:Menu --> le nouveau menu
        """
        #pas spécialement utile
        self.menu = new_menu
    
    def load_circuit(self,circuit:str) -> None:
        """
        load le circuit choisi dans le menu
        
        Parameters
        ------------------
        circuit:str --> le chemin vers le fichier .png représentant le circuit
        """
        #à faire : prendre les RoadTile dans le fichier.png représentant le circuit
        track = convert_track(circuit)
        grid = [[RoadTile(col=col_idx, row=row_idx, road_type=track[col_idx][row_idx])
                for row_idx in range(len(track[0]))] for col_idx in range(len(track))]
        self.circuit = Circuit(grid=grid)
        self.spawn_car()

    def spawn_car(self) -> None:
        """
        Met la voiture sur sa position de départ
        """
        start_positions = self.circuit.get_start_positions()
        col1,row1,angle1 = start_positions[1]#dictionnaire avec le player id comme key
        col2,row2,angle2 = start_positions[2]
        self.car = [Car(col1,row1,angle1), Car(col2,row2,angle2)]

    def update(self,audio) -> None:
        """
        Met à jour le jeu : la position des voitures si dans un circuit, menu? choix du circuit?
        """
        #à faire : menu ? choix du circuit ?
        if self.state != GameState.RACING or self.circuit is None:
            return
        for c in self.car :
            c.update_position()
import pygame
import sys
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, FPS,
    GameState
)
from model.game_model import GameModel
from view.game_view import GameView
from controller.input_handler import InputHandler


class GameController:
    """
    Représente le contrôle d'une voiture
    
    Attributes :
        screen:     --> la fenêtre du jeu
        clock:      --> l'horloge du jeu
        model:GameModel --> 
        view:GameView -->
        imput_handler:InputHandler --> manière de répondre à une touche du clavier pressée
        running:Bool --> définie si le jeu est en cours
    """

    def __init__(self):
        """
        Initialise une instance de la classe
        """
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.model = GameModel()
        self.view = GameView(self.screen)
        self.input_handler = InputHandler()
        self.running = True

    def run(self) -> None:
        """
        Met à jour le jeu en appliquant les actions prises depuis les touches du clavier
        
        Returns:
            None
        """
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)

    def handle_events(self) -> None:
        """
        Défini la réponse à une action sur la fenêtre de jeu ou sur le clavier
        
        Returns :
            None
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()

            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)

    def handle_keydown(self, key: int) -> None:
        """
        Défini la réponse lorsqu'une touche reste pressée longtemps
        
        Args :
            key:int --> la touche qui reste pressée
            
        Returns :
            None
        """

        state = self.model.state

        if state == GameState.MENU:
            self.handle_menu_key(key)

    def handle_menu_key(self, key: int) -> None:
        """
        Met en action la touche du menu qui est pressée
        
        Args :
            key:int --> la touche du menu pressée
            
        Returns :
            None
        """
        if key == pygame.K_RETURN:#reviens au début
            self.model.load_circuit()
            self.model.state = GameState.RACING
        elif key == pygame.K_ESCAPE:
            self.quit()

    def update(self) -> None:
        """
        Met à jour les attributs de la voiture en fonction des touches pressées
        """
        if self.model.state != GameState.RACING:
            return

        p1_input = self.input_handler.get_inputs()#récupère l'action
        car = self.model.car#récupère la voiture (comment différencier la voiture de quel joueur?)
        self.apply_input(car, p1_input)#applique l'action à la voiture
        self.model.update()#recursif pour une mise à jour continue du jeu

    def apply_input(self, car, player_input) -> None:
        """
        Applique à la voiture l'action d'une touche
        
        Args :
            car:GameModel.car --> la voiture d'un joueur
            player_input:dict[str:bool] --> dictionnaire contenant un masque booléen pour chaque action, 
                                    la seule à True étant celle corresponant à la touche pressée
        """
        if player_input['accelerate']:
            car.accelerate()
            #à faire : gérer les autres actions
        car.upate_position()

    def render(self) -> None:
        """
        Dessine le modèle
        """
        self.view.draw(self.model)

    def quit(self) -> None:
        """
        Quitte le jeu
        """
        self.running = False
        pygame.quit()
        sys.exit()

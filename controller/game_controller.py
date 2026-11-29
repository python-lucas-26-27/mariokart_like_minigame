import pygame
import sys
import constants as c
from model.game_model import GameModel
from view.game_view import GameView
from controller.input_handler import InputHandler
from controller.audio_controller import AudioController

UP_KEYS = (pygame.K_UP, pygame.K_z)  #Les deux joueurs peuvent naviguer dans les menus
DOWN_KEYS = (pygame.K_DOWN, pygame.K_s)

class GameController:
    """
    Représente le contrôle des voitures
    
    Attributes :
        screen:pygame.Surface--> la fenêtre du jeu
        clock:pygame.Clock--> l'horloge du jeu
        model:GameModel --> le modèle de la partie
        view:GameView --> le visuel de la partie
        input_handler:InputHandler --> manière de répondre à une touche du clavier pressée
        audio_handler:AudioController --> gère l'audio de la partie
        running:Bool --> définie si le jeu est en cours
    """

    def __init__(self):
        """
        Initialise une instance de la classe
        """
        
        self.screen = pygame.display.set_mode((c.WINDOW_WIDTH, c.WINDOW_HEIGHT), pygame.SCALED | pygame.RESIZABLE) # Création de la fenêtre graphique (SCALED : l'image s'adapte à la taille de la fenêtre)
        self.clock = pygame.time.Clock() #le temps
        self.model = GameModel()
        self.view = GameView(self.screen) #le visuel
        self.input_handlers = [InputHandler(keybinds) for keybinds in self.model.keybinds] #gestion des touches pour chaque joueur
        self.audio_handler = AudioController(self.model) #l'audio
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
            self.music()
            self.clock.tick(c.FPS)
            

    def handle_events(self) -> None:
        """
        Défini la réponse à un pygame.event.Event, comme quit, keydown, mousemotion, etc.
        
        Returns :
            None
        """
        for event in pygame.event.get():#event est un pygame.event.Event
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

        # if key == pygame.K_F11:  #Passage en plein écran (si on fait F11)
        #     try:
        #         pygame.display.toggle_fullscreen()
        #     except pygame.error:
        #         print("Plein écran non disponible")  #pour handle si pas possible de passer en plein écran sans faire crash le jeu
        #     return
        
        self.update()

        
    def handle_menu_key(self, menu, key: int) -> None:
        """
        Met en action la touche du menu qui est pressée
        
        Args :
            key:int --> la touche du menu pressée
            
        Returns :
            None
        """
        if key in UP_KEYS:
            menu.move(-1)
        elif key in DOWN_KEYS:
            menu.move(1)
        elif key == pygame.K_RETURN:
            menu.select()  #Chaque menu fait sa propre action
        elif key == pygame.K_ESCAPE:
            menu.back()
        
        menu = self.model.current_menu()
        if menu is not None:  #Si on est dans un menu
            self.handle_menu_key(menu, key)
        elif self.model.state == c.GameState.RACING and key == pygame.K_ESCAPE:  #Pas de menu en course : Echap ouvre la pause
            self.model.change_state(c.GameState.PAUSE)
        elif self.model.state == c.GameState.RACING:
            for index, handler in enumerate(self.input_handlers):
                if handler.is_item_key(key):
                    self.model.use_item(index)

        if self.model.state == c.GameState.LOADING:  #Un circuit vient d'être choisi
            self.render()  #On affiche l'écran de chargement avant de charger, sinon il n'apparaîtrait jamais
            self.model.start_race()

        if self.model.state == c.GameState.QUIT:  #Le menu a demandé à quitter : c'est le contrôleur qui arrête le jeu
            self.quit()
        

    def update(self) -> None:
        """
        Met à jour les attributs de la voiture en fonction des touches pressées
        """
        if self.model.state != c.GameState.RACING:
            return

        for car, handler in zip(self.model.car, self.input_handlers):
            player_input = handler.get_inputs() #ditionnaire booléen avec toutes les actions possibles, seule l'action choisie est à True
            self.apply_input(car, player_input)
        self.model.update(self.audio_handler)#met à jour le jeu

    def apply_input(self, car, player_input) -> None:
        """
        Applique à la voiture l'action d'une touche
        
        Args :
            car:GameModel.car --> la voiture d'un joueur
            player_input:dict[str:bool] --> dictionnaire contenant un masque booléen pour chaque action, 
                                    la seule à True étant celle corresponant à la touche pressée
        """
        if "accelerate" in player_input and player_input["accelerate"] :
            car.accelerate()
        elif "decelerate" in player_input and player_input["decelerate"] :
            car.decelerate()
        elif "left" in player_input and player_input["left"] :
            car.turn_left()
        elif "right" in player_input and player_input["right"] :
            car.turn_right()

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

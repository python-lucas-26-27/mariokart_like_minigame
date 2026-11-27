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
        
        self.screen = pygame.display.set_mode((c.WINDOW_WIDTH, c.WINDOW_HEIGHT), pygame.SCALED | pygame.RESIZABLE) # Création de la fenêtre graphique (SCALED : l'image s'adapte à la taille de la fenêtre)
        self.clock = pygame.time.Clock() # Initialisation de l'horloge interne du jeu
        self.model = GameModel() # Instanciation de notre classe GameModel
        self.view = GameView(self.screen) # Connexion entre la partie graphique et la fenêtre de l'écran
        self.input_handlers = [InputHandler(keybinds) for keybinds in self.model.keybinds] # Initialisation du module pour gérer les entrées de  l'utilisateur
        self.audio_handler = AudioController(self.model) #Il faut passer le modele pour que le controle de la musique sache l'etat du jeu.
        self.running = True # Booléen qui maintient la boucle du jeu active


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

        if key == pygame.K_F11:  #Passage en plein écran (si on fait F11)
            try:
                pygame.display.toggle_fullscreen()
            except pygame.error:
                print("Plein écran non disponible")  #pour handle si pas possible de passer en plein écran sans faire crash le jeu
            return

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

    def update(self) -> None:
        """
        Met à jour les attributs de la voiture en fonction des touches pressées
        """
        if self.model.state != c.GameState.RACING:
            return

        for player, handler in zip(self.model.players, self.input_handlers):
            player_input = handler.get_inputs() # Récupération d'un dictionnaire comportant toutes les actions avec un booléen
            self.apply_input(player.car, player_input) # Application du dictionnaire des inputs sur l'instance de la voiture
        self.model.update(self.audio_handler) # #recursif pour une mise à jour continue du jeu

    def apply_input(self, car, player_input) -> None:
        """
        Applique à la voiture l'action d'une touche
        
        Args :
            car:GameModel.car --> la voiture d'un joueur
            player_input:dict[str:bool] --> dictionnaire contenant un masque booléen pour chaque action, 
                                    la seule à True étant celle corresponant à la touche pressée
        """
        car.compute_new_metrics(player_input)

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

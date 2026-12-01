import pygame

class InputHandler:
    """
    Définie l'action prise pour un joueur lorsqu'une touche du clavier est pressée
    
    Attributes
    ------------------
    mapping:dict(pygame.key.keycode : str) --> met en correspondance une touche d'un clavier avec
                                            action dans le jeu pour un joueur.
    """

    def __init__(self,keymap:dict[pygame.key.key_code : str]):
        """
        Initialise la classe
        
        Parameters
        ----------------
        keymap:dict[pygame.key.keycode : str] --> l'action à réaliser lorsqu'un jour presse une de
                                                ses touches
        """
        self.mapping = keymap

    def get_inputs(self) -> dict:
        """
        Donne l'action à réaliser lorsqu'une touche est pressée

        Output
        --------------
        dict: dictionnaire booléen des actions possibles. L'action a réaliser est 
                    la seule dont la valeur est True
        """
        
        keys = pygame.key.get_pressed()
        p = {action: False for action in self.mapping.values()}

        for key, action in self.mapping.items():
            if keys[key]:
                p[action] = True

        return p

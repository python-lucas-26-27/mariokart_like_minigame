import pygame

#met en correspondance une touche avec une action.
#ex : {flèche du haut : accélérer, flèche du bas : freiner, d : tourner à droite}
MAPPING = {
    pygame.K_UP:     "accelerate",
    pygame.K_DOWN:   "decelerate",
    pygame.K_LEFT:   "left",
    pygame.K_RIGHT:  "right"
}

MAPPING_2 = {
    pygame.K_d:      "right",
    pygame.K_q:      "left",
    pygame.K_s:      "decelerate",
    pygame.K_z:      "accelerate"
}


class InputHandler:
    """
    Définie l'action prise pour un joueur lorsqu'une touche du clavier est pressée
    
    Attributes
        mapping:dict(pygame.key.keycode : str) --> met en correspondance une touche d'un clavier avec
                                                    action dans le jeu pour un joueur.
    """

    def __init__(self):
        """
        Initialise la classe
        """
        self.mapping = MAPPING

    def get_inputs(self) -> dict:
        """
        Donne l'action à réaliser lorsqu'une touche est pressée

        Returns:
            dict: dictionnaire booléen des actions possibles. L'action a réaliser est 
                    la seule dont la valeur est True
        """
        keys = pygame.key.get_pressed()
        p = {action: False for action in self.mapping.values()}

        for key, action in self.mapping.items():
            if keys[key]:
                p[action] = True

        return p

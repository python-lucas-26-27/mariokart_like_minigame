import pygame

WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
FPS = 60#frame per second

TILE_SIZE = 64
GRID_COLS = 16
GRID_ROWS = 12

#-----Voiture-----
CAR_ACCELERATION = 0.05
CAR_ANGLE = 0.1#angle de la voiture avec l'horizontale, en radians
CAR_WIDTH = 30
CAR_HEIGHT = 50

MAX_SPEED = 1#pixel par frame, vitesse maximale de la voiture

#met en correspondance une touche avec une action.
#ex : {flèche du haut : accélérer, flèche du bas : freiner, d : tourner à droite}
MAP_1 = {
    pygame.K_UP:     "accelerate",
    pygame.K_DOWN:   "decelerate",
    pygame.K_LEFT:   "left",
    pygame.K_RIGHT:  "right"
}

MAP_2 = {
    pygame.K_d:      "right",
    pygame.K_q:      "left",
    pygame.K_s:      "decelerate",
    pygame.K_z:      "accelerate"
}

class GameState:
    """
    Représente l'état du jeu : si on est sur le fenêtre du menu ("menu"), en pleine course ("racing"), 
    en pause ("pause"), etc.
    """
    MENU = "menu"
    RACING = "racing"
    TRACK_SELECT = "track_select"
    LOADING = "loading"
    PAUSE = "pause"
    QUIT = "quit"

#----- Terrains -----
GROUND_TYPES = ["route","herbe","glace"]
#coefficient de traction pour différents types de terrain : 
# très bas pour la glace, très haut pour le sable ou l'herbe
# compris entre 0 et 1
TRACTION_COEFF = {"route": 0.7, "herbe": 0.9}
#coefficient de dérapage pour différents types de terrain :
#très bas pour la route, très haut pour la glace
DRIFT_COEFF = {"route": 0.2, "glace": 0.9}
FRICTION_COEFFS = [1.8 ,0.75,0,0.4] #route, herbe, mur, glace


#Coefficients de la Magic Tire Equation
PACEJKA_B_LONG = 10
PACEJKA_C_LONG = 1.4
PACEJKA_E_LONG = -1
PACEJKA_B_LAT = 10
PACEJKA_C_LAT = 1.3 #palier à environ 0.89 du pic
PACEJKA_E_LAT = -2.2 #place le pic à un glissement d'environ 0.15, comme en longitudinal

# --- Couleurs UI ---
COLOR_BG = (15, 15, 25)
COLOR_TEXT = (240, 240, 240)
COLOR_ACCENT = (255, 200, 0)
COLOR_PANEL = (30, 30, 50)
COLOR_PANEL_BORDER = (60, 60, 100)
COLOR_HINT = (150, 150, 170)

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

class GameState:
    MENU = "menu"
    RACING = "racing"

#----- Terrains -----
GROUND_TYPES = ["route","herbe","glace"]
#coefficient de traction pour différents types de terrain : 
# très bas pour la glace, très haut pour le sable ou l'herbe
# compris entre 0 et 1
TRACTION_COEFF = {"route": 0.7, "herbe": 0.9}
#coefficient de dérapage pour différents types de terrain :
#très bas pour la route, très haut pour la glace
DRIFT_COEFF = {"route": 0.2, "glace": 0.9}

# --- Couleurs UI ---
COLOR_BG = (15, 15, 25)
COLOR_TEXT = (240, 240, 240)
COLOR_ACCENT = (255, 200, 0)
COLOR_PANEL = (30, 30, 50)
COLOR_PANEL_BORDER = (60, 60, 100)

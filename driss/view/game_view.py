import pygame
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, TILE_SIZE,
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT, COLOR_PANEL, COLOR_PANEL_BORDER,
    GameState
)
from model.game_model import GameModel


class GameView:

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 24)

    def draw(self, model: GameModel) -> None:
        self.screen.fill(COLOR_BG)
        if model.state == GameState.MENU:
            self._draw_menu(model)
        elif model.state == GameState.RACING:
            self._draw_racing(model)
        pygame.display.flip()

    def _draw_menu(self, model: GameModel) -> None:
        cx = WINDOW_WIDTH // 2

        title_surf = self.font.render(
            "Jeu de course 2D", True, COLOR_ACCENT)
        self.screen.blit(title_surf, title_surf.get_rect(center=(cx, 160)))

        options = [("JOUER (Enter)", GameState.RACING),
                   ("QUITTER (Escape)", None)]
        for i, (label, _) in enumerate(options):
            y = 320 + i * 80
            rect = pygame.Rect(cx - 140, y - 25, 280, 50)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,
                             rect, 2, border_radius=8)
            text_surf = self.font.render(
                label, True, COLOR_ACCENT if i == 0 else COLOR_TEXT)
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))

    def _draw_racing(self, model: GameModel) -> None:

        circuit = model.circuit
        if circuit is None:
            return
        if model.circuit_texture is None:
            for row in circuit.grid:
                for tile in row:
                    self.screen.blit(
                        tile.get_sprite(), (tile.col * TILE_SIZE, tile.row * TILE_SIZE)
                    )
        else:
            self.screen.blit(model.circuit_texture, (0, 0))
        self._draw_blocks(circuit)
        surf, rect = model.car.get_rotated_sprite()
        self.screen.blit(surf, rect)

    def _area_to_rect(self, circuit, area):
        """Convertit les coordonnées de la carte en rectangle à afficher."""
        left, top = circuit.project_point(*area[:2])
        right, bottom = circuit.project_point(*area[2:])
        return pygame.Rect(left, top, right - left + 1, bottom - top + 1)

    def _draw_finish_line(self, circuit):
        """Dessine la ligne d'arrivée en damier."""

        if circuit.finish_area is None:
            return

        rect = self._area_to_rect(circuit, circuit.finish_area)
        square_size = 8

        for y in range(rect.top, rect.bottom, square_size):
            for x in range(rect.left, rect.right, square_size):

                i = (x - rect.left) // square_size
                j = (y - rect.top) // square_size

                color = (245, 245, 245) if (i + j) % 2 == 0 else (20, 20, 20)

                square = pygame.Rect(
                    x, y,
                    min(square_size, rect.right - x),
                    min(square_size, rect.bottom - y)
                )

                pygame.draw.rect(self.screen, color, square)

    def _draw_flag(self, x, y, number):
        """Dessine un drapeau numéroté."""

        # Ombre et pied du drapeau
        pygame.draw.ellipse(
            self.screen, (50, 50, 50),
            (x - 7, y - 3, 14, 6)
        )

        # Mât
        pygame.draw.line(
            self.screen, (230, 230, 230),
            (x, y), (x, y - 30), 4
        )

        # Drapeau jaune
        points = [
            (x, y - 30),
            (x + 32, y - 20),
            (x, y - 10)
        ]

        pygame.draw.polygon(
            self.screen, (255, 215, 40), points
        )

        pygame.draw.polygon(
            self.screen, (100, 75, 15), points, 2
        )

        # Numéro du checkpoint
        label = self.font.render(
            str(number), True, (30, 30, 30)
        )

        self.screen.blit(label, (x + 4, y - 29))

    def _draw_checkpoints(self, circuit):
        """Affiche les points de passage et leurs drapeaux."""

        for checkpoint in circuit.checkpoint_areas:

            rect = self._area_to_rect(circuit, checkpoint["area"])
            number = checkpoint["id"]

            # Zone de passage semi-transparente
            zone = pygame.Surface(rect.size, pygame.SRCALPHA)
            zone.fill((255, 215, 40, 55))
            self.screen.blit(zone, rect.topleft)

            # Adaptation à l'orientation du checkpoint
            if rect.height >= rect.width:
                positions = [
                    (rect.centerx, rect.top),
                    (rect.centerx, rect.bottom - 1)
                ]
            else:
                positions = [
                    (rect.left, rect.centery),
                    (rect.right - 1, rect.centery)
                ]

            for x, y in positions:
                self._draw_flag(x, y, number)

    def _draw_boosts(self, circuit):
        """Dessine les plaques d'accélération."""

        for boost in circuit.boost_areas:

            rect = self._area_to_rect(circuit, boost["area"])

            pygame.draw.rect(
                self.screen, (220, 125, 25),
                rect, border_radius=4
            )

            pygame.draw.rect(
                self.screen, (255, 220, 60),
                rect, 3, border_radius=4
            )

            for i in range(1, 4):

                y = rect.top + i * rect.height // 4

                pygame.draw.line(
                    self.screen, (255, 240, 150),
                    (rect.left + 5, y),
                    (rect.right - 5, y),
                    4
                )

    def _draw_blocks(self, circuit):
        """Affiche les blocs visibles du circuit."""

        self._draw_finish_line(circuit)
        self._draw_checkpoints(circuit)
        self._draw_boosts(circuit)
        self._draw_special_blocks(circuit)

    def _draw_special_blocks(self, circuit):
        """Dessine les blocs à effet spécial."""

        styles = {
            "direction_lock": ((40, 120, 220), "↔"),
            "brake_lock": ((210, 50, 50), "B"),
            "engine_cut": ((140, 65, 200), "M"),
            "reset": ((35, 160, 85), "R")
        }

        for special in circuit.special_areas:

            rect = self._area_to_rect(circuit, special["area"])
            color, symbol = styles[special["effect"]]

            pygame.draw.rect(
                self.screen, color, rect,
                border_radius=4
            )

            pygame.draw.rect(
                self.screen, (255, 255, 255),
                rect, 2, border_radius=4
            )

            label = self.font.render(
                symbol, True, (255, 255, 255)
            )

            self.screen.blit(
                label,
                label.get_rect(center=rect.center)
            )

from pathlib import Path

import pygame

from constants import GameState, GRID_ROWS, GRID_COLS
from model.car import Car
from model.circuit import Circuit
from model.road_tile import RoadTile
from tools.track_converter import TERRAIN_NAMES, convert_track


DEFAULT_TRACK = Path(__file__).resolve().parents[1] / "assets/tracks/03_mushroom_valley.png"


class GameModel:

    def __init__(self):
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.car: Car | None = None
        self.circuit_texture: pygame.Surface | None = None

    def load_circuit(self, track_path: str | Path = DEFAULT_TRACK) -> None:
        track_path = Path(track_path)
        image = pygame.image.load(track_path)
        terrain_grid = convert_track(image)
        grid = [
            [RoadTile(col, row, terrain_grid[row][col]) for col in range(GRID_COLS)]
            for row in range(GRID_ROWS)
        ]
        circuit = Circuit(grid)
        config = track_path.with_suffix(".json")
        if config.is_file():
            circuit.load_blocks(config, image.get_size())
        texture = track_path.with_name(f"{track_path.stem}_texture.png")
        self.circuit_texture = (
            pygame.transform.smoothscale(
                pygame.image.load(texture), (circuit.pixel_width(), circuit.pixel_height())
            )
            if texture.is_file()
            else None
        )
        self.circuit = circuit
        self.spawn_car()

    def count_terrains(self) -> dict[str, int]:
        if self.circuit is None:
            return {}
        counts = dict.fromkeys(TERRAIN_NAMES, 0)
        for row in self.circuit.grid:
            for tile in row:
                counts[TERRAIN_NAMES[tile.road_type]] += 1
        return counts

    def spawn_car(self) -> None:
        self.car = Car(7, 1)

    def update(self) -> None:
        if self.state != GameState.RACING or self.circuit is None:
            return
        self.car.update_position()

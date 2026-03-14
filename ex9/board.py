from typing import Tuple, List, Optional
from car import Car

Coordinates = Tuple[int, int]

class Board:

    def __init__(self) -> None:
        self.size = 7
        self.cars = {}

    def __str__(self) -> str:
        board = [['.' for _ in range(self.size)] for _ in range(self.size)]

        for car in self.cars.values():
            for row, col in car.car_coordinates():
                if 0 <= row < self.size and 0 <= col < self.size:
                    board[row][col] = car.get_name()

        for r in range(self.size):
            if r == 3:
                board[r].append('>')
            else:
                board[r].append(' ')

        board_str = '\n'.join([' '.join(row) for row in board])
        return board_str

    def cell_list(self) -> List[Coordinates]:
        cells= []
        for row in range(self.size):
            for col in range(self.size):
                cells.append((row, col))
        cells.append((3, 7))
        return cells

    def possible_moves(self) -> List[Tuple[str, str, str]]:
        moves = []

        for car in self.cars.values():
            for move_key, description in car.possible_moves().items():
                must_to_move = car.movement_requirements(move_key)
                if all(self.cell_content(coord) is None for coord in must_to_move):
                    moves.append((car.get_name(), move_key, description))

        return moves

    def target_location(self) -> Coordinates:
        return (3, 7)

    def cell_content(self, coordinates: Coordinates) -> Optional[str]:
        for car in self.cars.values():
            if coordinates in car.car_coordinates():
                return car.get_name()

        return None

    def add_car(self, car: Car) -> bool:
        name = car.get_name()

        if name != name.upper() or len(name) != 1 or name.isalpha() == False:
            return False

        for row, col in car.car_coordinates():
            if not (0 <= row < self.size and 0 <= col < self.size):
                return False
            if self.cell_content((row, col)) is not None:
                return False

        self.cars[car.name] = car
        return True

    def move_car(self, name: str, move_key: str) -> bool:
        if name not in self.cars:
            return False
        car = self.cars[name]

        if move_key not in car.possible_moves():
            return False

        required = car.movement_requirements(move_key)

        for row, col in required:
            if (row, col) != self.target_location() and not (0 <= row < self.size and 0 <= col < self.size):
                return False

        if not all(self.cell_content(coord) is None for coord in required):
            return False

        return car.move(move_key)

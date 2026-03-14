from typing import Tuple, List, Dict

Coordinates = Tuple[int, int]

class Car:
    MOVE_DESCRIPTIONS_VERTICAL = {'u': "move up", 'd': "move down"}

    MOVE_DESCRIPTIONS_HORIZONTAL = {'l': "move left", 'r': "move right"}

    def __init__(self, name: str, length: int, location: Coordinates, 
                 orientation: int) -> None:
        self.name = name
        self.length = length
        self.location = location
        self.orientation = orientation

    def car_coordinates(self) -> List[Coordinates]:
        dir_list = []
        if self.orientation == 0:
            for x in range(self.length):
                dir_list.append((self.location[0] + x, self.location[1]))
        elif self.orientation == 1:
            for x in range(self.length):
                dir_list.append((self.location[0], self.location[1] + x))
        return dir_list

    def possible_moves(self) -> Dict[str, str]:
        if self.orientation == 0:
            return Car.MOVE_DESCRIPTIONS_VERTICAL
        elif self.orientation == 1:
            return Car.MOVE_DESCRIPTIONS_HORIZONTAL
        return {}

    def movement_requirements(self, move_key: str) -> List[Coordinates]:
        row, col = self.location

        if move_key == "u" and self.orientation == 0:
            return [(row - 1, col)]
        elif move_key == "d" and self.orientation == 0:
            return [(row + self.length, col)]
        elif move_key == "l" and self.orientation == 1:
            return [(row, col - 1)]
        elif move_key == "r" and self.orientation == 1:
            return [(row, col + self.length)]
        return []

    def move(self, move_key: str) -> bool:
        row, col = self.location

        if move_key == "u" and self.orientation == 0:
            self.location = (row - 1, col)
            return True
        elif move_key == "d" and self.orientation == 0:
            self.location = (row + 1, col)
            return True
        elif move_key == "l" and self.orientation == 1:
            self.location = (row, col - 1)
            return True
        elif move_key == "r" and self.orientation == 1:
            self.location = (row, col + 1)
            return True
        return False

    def get_name(self) -> str:
        return self.name


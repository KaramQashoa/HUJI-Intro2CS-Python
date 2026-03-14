from board import Board

class Game:
    """
    Add a class description here.
    Write briefly about the purpose of the class.
    """

    def __init__(self, board: Board) -> None:
        self.board = board

    def __single_turn(self):
        print(self.board)
        print("Available moves:")
        for name, key, desc in self.board.possible_moves():
            print(f"{name},{key}: {desc}")

        user_input = input("Enter your move (e.g. R,r) or ! to quit: ").strip()

        if user_input == "!":
            return False

        if ',' not in user_input or len(user_input) != 3:
            print("Invalid format.")
            return True

        name, move_key = user_input.split(',')

        if not self.board.move_car(name, move_key):
            print("Invalid move.")
        else:
            print("Move performed.")
            print(self.board)

        return True

    def play(self) -> None:
        print("Welcome to Rush Hour!\n")

        while True:
            for car in self.board.cars.values():
                if self.board.target_location() in car.car_coordinates():
                    print("Congratulations! You won!")
                    print(self.board)
                    return

            if not self.__single_turn():
                print("Game ended by user.")
                return

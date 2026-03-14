import helper
import board
import car
import game
import sys

def main():
    config_path = sys.argv[1]
    config_data = helper.load_json(config_path)
    play_board = board.Board()


    for name, data in config_data.items():
        length, location, orientation = data
        play_car = car.Car(name, length, (location[0], location[1]), orientation)
        play_board.add_car(play_car)

    play_game = game.Game(play_board)
    play_game.play()

if __name__ == "__main__":
    main()
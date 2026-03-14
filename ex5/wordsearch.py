import sys
from typing import Tuple

DIRECTIONS = {
    "u": (-1, 0),  # up
    "d": (1, 0),   # down
    "l": (0, -1),  # left
    "r": (0, 1),   # right
    "w": (-1, 1),  # up-right
    "x": (-1, -1), # up-left
    "y": (1, 1),   # down-right
    "z": (1, -1),  # down-left
}

def which_directions(dirc):
    if dirc == "u":
        return DIRECTIONS["u"]
    elif dirc == "d":
        return DIRECTIONS["d"]
    elif dirc == "l":
        return DIRECTIONS["l"]
    elif dirc == "r":
        return DIRECTIONS["r"]
    elif dirc == "w":
        return DIRECTIONS["w"]
    elif dirc == "x":
        return DIRECTIONS["x"]
    elif dirc == "y":
        return DIRECTIONS["y"]
    else:
        return DIRECTIONS["z"]


def dir_to_list (dir):
    list = []
    for i in range(len(dir)):
        flag = False
        for ind_dir_fin in range(len(list)):
            if dir[i] == list[ind_dir_fin]:
                flag = True

        if flag == False:
            list.append(dir[i])
            flag = False
        flag = False
    return list



def read_wordlist(filename: str) -> list[str]:
    with open(filename, 'r') as file:
        return [line.strip() for line in file]



def read_matrix(filename: str) -> list[list[str]]:
    with open(filename, 'r') as file:
        return [line.strip().split(',') for line in file]



def find_words(word_list: list[str], matrix: list[list[str]], directions: str) -> list[Tuple[str, int]]:
    result = []
    list_dir = dir_to_list(directions)

    for ind_word_list in word_list:
        cuont = 0

        for ind_direction in range(len(list_dir)):
            name = ind_word_list
            move_direction = which_directions(list_dir[ind_direction])
            row_dir = move_direction[0]
            col_dir = move_direction[1]
            for row in range(len(matrix)):
                for col in range(len(matrix[row])):
                        flag = False
                        col_move = col
                        row_move = row
                        for chr_name in range(len(name)):
                            if not (0 <= row_move < len(matrix)) or not (0 <= col_move < len(matrix[0]))\
                                    or matrix[row_move][col_move] != name[chr_name]:
                                flag = True
                                break
                            row_move += row_dir
                            col_move += col_dir

                        if flag == False:
                            cuont += 1

        if cuont > 0:
            result.append((ind_word_list, cuont))

    return result





def write_output(results:list[tuple[str,int]], filename: str) -> None:
    with open(filename, 'w') as file:
        for tup in results:
            word = tup[0]
            count = tup[1]
            file.write((word + "," + str(count)) + "\n")



def main():
    import sys
    word_file = sys.argv[1]
    matrix_file = sys.argv[2]
    output_file = sys.argv[3]
    directions = sys.argv[4]

    word_list = read_wordlist(word_file)
    matrix = read_matrix(matrix_file)
    results = find_words(word_list, matrix, directions)
    write_output(results, output_file)



if __name__ == "__main__":
    main()
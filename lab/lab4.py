import sys
from types import NoneType

import lab4

EMP = 0
GRAFIT = 1
TAKE_GRAFIT = 2
PLAYER_1 = 11
PLAYER_2 = 12
CURENT_PLAYER = PLAYER_1


RED = "\033[7;31m"
BLUE = "\033[7;34m"
CYAN = "\033[7;36m"
BROWN = "\033[7;33m"
MAGENTA = "\033[7;35m"
RESET = "\033[0m"

if sys.stdout.isatty():
    print_mapping={EMP:f'{NoneType}. {RESET}',
                   GRAFIT: f'{BROWN}. {RESET}'
                   }
    err_str=f'{MAGENTA}? {RESET}'
else:
    print_mapping={GRAFIT:'| ',
                   EMP:'  ',
                   TAKE_GRAFIT:'O '
                   }
    err_str='? '

def str_row(board, i):
    if i<len(board):
        return (str(i+1).rjust(2)+' '+
                ''.join(print_mapping.get(board[i][j],err_str) for j in range(len(board[i]))))
    else:
        return ''



def init_board(row):
    #row, columns
    curent_grafit = 1
    add_grafit = 1
    for i in range(row):
        add_grafit = add_grafit + 2
    add_grafit = add_grafit - 2
    columns = add_grafit

    #make_board
    board = []
    for i in range(row):
        col = []
        for j in range(columns):
            col.append(EMP)
        board.append(col)

    #int_Grafit
    start_grafit = (columns) / 2
    num_grafit = 1
    for row in range(0 , row, 1):
        for ind_grafit in range(int(start_grafit), int(start_grafit) + num_grafit):
            board[row][ind_grafit] = GRAFIT

        start_grafit -= 1
        num_grafit += 2

    return board

def get_next_player(board, start_row):
    if lab4.CURENT_PLAYER == lab4.PLAYER_1:
        inp = get_input("inter the number of the player1 you want to take grafit: ")
        lab4.CURENT_PLAYER = lab4.PLAYER_2
    elif lab4.CURENT_PLAYER == 12:
        inp = get_input("inter the number of the player2 you want to take grafit: ")
        lab4.CURENT_PLAYER = lab4.PLAYER_1

    while inp == "":
        inp = get_input("error inter, you must to inter number: ")


    while check_amount_taken(board, start_row, inp) == False:
        inp = get_input("error inter, you must to inter number: ")

        num_inp_str = 0
        while num_inp_str < len(inp) or inp == "":
            while (inp[num_inp_str] != "0" and inp[num_inp_str] != "1" and inp[num_inp_str] != "2" and
                   inp[num_inp_str] != "3" and inp[num_inp_str] != "4" and inp[num_inp_str] != "5" and
                   inp[num_inp_str] != "6" and inp[num_inp_str] != "7" and inp[num_inp_str] != "8" and
                   inp[num_inp_str] != "9" or inp == ""):
                   inp = get_input("error inter, you must to inter number: ")
                   num_inp_str = 0
            num_inp_str += 1

    return int(inp)


def print_board(board1: object, board2: object = None)-> None:
    '''Prints a clear board and a hidden board side by side.
        If board2 is None, prints only a clear board.
        Assumes the boards are valid.
        Will work for boards with at most 99 rows and 26 columns'''
    boards = [board1] if board2 is None else [board1, board2]
    header = "   " + ''.join([chr(j + ord('A')) + ' ' for j in range(len(board1[0]))])
    sep = 10 * ' '
    print(*(header for board in boards), sep=sep)
    for i in range(max(len(board) for board in boards)):
        print(*(str_row(board, i) for board in boards), sep=sep)

def is_board_empty(board):
    for row in range(len(board)):
        for col in range(len(board[0])):
            if board[row][col] == GRAFIT:
                return False

    return True

def get_input(msg):
    return input(msg)

def check_row_number_validity(board, row):
    num_grafit = 0

    for Scan_row in range(0, len(board[row])):
        if board[row][Scan_row] == GRAFIT:
            num_grafit += 1
    return num_grafit


def check_amount_taken(board, ind_row, amount_taken_grafit):
    num_grafit = check_row_number_validity(board, ind_row)

    if int(amount_taken_grafit) < 0 or int(amount_taken_grafit) > num_grafit:
        return False
    else:
        return True

def start_taken(board):
    for ind_row in range(len(board) - 1, -1, -1):
        for ind_col in range(len(board[0]) - 1, -1, -1):
            if board[ind_row][ind_col] == GRAFIT:
                return (ind_row, ind_col)

    return None


def run_game():
    inp = get_input("inter the number of the rows you want: ")

    #check_if_input_strng
    while inp == "":
        inp = get_input("inter the number of the rows you want: ")

    num_inp_str = 0
    while num_inp_str < len(inp) or inp == "":
        while (inp[num_inp_str] != "0" and inp[num_inp_str] != "1" and inp[num_inp_str] != "2" and
            inp[num_inp_str] != "3" and inp[num_inp_str] != "4" and inp[num_inp_str] != "5" and
            inp[num_inp_str] != "6" and inp[num_inp_str] != "7" and inp[num_inp_str] != "8" and
            inp[num_inp_str] != "9" or inp == ""):
            inp = get_input("error inter, you must to inter number: ")
            num_inp_str = -1

        num_inp_str += 1

    #creat board
    board = init_board(int(inp))

    print_board(board)

    while is_board_empty(board) == False:

        #amount_taken_+_ind_start(row,col)
        start_row = start_taken(board)[0]
        start_col = start_taken(board)[1]
        print(start_row)

        amount_take_grafit_player = get_next_player(board, start_row)
        print(amount_take_grafit_player)



        #check_amount_taken
        if start_row != None:

            while check_amount_taken(board,start_row,  int(amount_take_grafit_player)) == False:
                print(check_amount_taken(board,start_row,  int(amount_take_grafit_player)))
                for num_inp_str in range((len(inp) - 1)):
                    while (str(inp[num_inp_str]) != "0" and str(inp[num_inp_str]) != "1" and str(inp[num_inp_str]) != "2" and
                            str(inp[num_inp_str]) != "3" and str(inp[num_inp_str]) != "4" and str(inp[num_inp_str]) != "5" and
                            str(inp[num_inp_str]) != "6" and str(inp[num_inp_str]) != "7" and str(inp[num_inp_str]) != "8" and
                            str(inp[num_inp_str]) != "9"):
                        amount_take_grafit_player = get_input("error intere, you must to inter number: ")
                        num_inp_str = 0

        else:
            if CURENT_PLAYER == PLAYER_1:
                print("player 1 win")
            else:
                print("player 2 win")


        #take_grafit
        for ind_col in range(start_col, start_col - int(amount_take_grafit_player), -1):
            board[start_row][ind_col] = TAKE_GRAFIT

        print_board(board)

    if CURENT_PLAYER == PLAYER_1:
        print("player 1 win")
    else:
        print("player 2 win")

    lab4.CURENT_PLAYER = lab4.PLAYER_1







if __name__ == "__main__":
    run_game()
import helper

def init_board(rows, columns):
    board = []
    for i in range(rows):
        lst_row = []
        for j in range(columns):
            lst_row.append(helper.WATER)
        board.append(lst_row)
        lst_row = []
    return board

def valid_ship(board, size, loc):
    ind_top_ship = loc[0] + size
    if ind_top_ship > len(board) or loc[1] > (len(board[0]) - 1):
        return False
    if loc[0] < 0 or loc[1] < 0:
        return False
    for i in range(size - 1):
        if board[loc[0] + i][loc[1]] != helper.WATER:
            return False
    return True

def cell_name_to_loc(name):
    ind_row = int(name[1:]) - 1
    ind_col = name[:1]
    ind_col = ord(ind_col) - ord('A')
    return ind_row, ind_col

def is_correct_ship(player_board, ship):
    input_ship = helper.get_input("Enter a valid top location for ship of size " + str(ship) + ": ").upper()
    while helper.is_cell_name(input_ship) is False:
        helper.show_msg("Location not valid!")
        helper.show_board(player_board)
        input_ship = helper.get_input("Enter a valid top location for ship of size " + str(ship) + " : ").upper()

    loc_ship = cell_name_to_loc(input_ship)

    while helper.is_cell_name(input_ship) is False or valid_ship(player_board, ship, loc_ship) is False:
        helper.show_msg("Location not valid!")
        helper.show_board(player_board)
        input_ship = helper.get_input("Enter a valid top location for ship of size " + str(ship) + " : ").upper()
        if helper.is_cell_name(input_ship) is True:
            loc_ship = cell_name_to_loc(input_ship)



    loc_ship = cell_name_to_loc(input_ship)

    return loc_ship

def create_player_board(rows, columns, ship_sizes):
    player_board = init_board(rows, columns)

    for ship in ship_sizes:
        if ship > len(player_board):
            return False

    for ship in ship_sizes:
        #check if the start of the first loc is correct
        helper.show_board(player_board)
        loc_ship = is_correct_ship(player_board, ship)

        #scan if there is another ship in the chosen place
        for i in range(ship):
            if player_board[loc_ship[0] + i][loc_ship[1]] != helper.WATER:
                i = 0

                # new loc
                helper.show_msg("Location not valid!")
                helper.show_board(player_board)
                loc_ship = is_correct_ship(player_board, ship)

        # put the ship in the place
        for i in range(ship):
            player_board[loc_ship[0] + i][loc_ship[1]] = helper.SHIP

    return player_board

def create_computer_board(rows, columns, ship_sizes):
    computer_board = init_board(rows, columns)
    locations = []

    for row in range(rows):
        for column in range(columns):
            if computer_board[row][column] == helper.WATER:
                locations.append((row, column))

    for ship in ship_sizes:
        #chose location
        loc = helper.choose_ship_location(computer_board, ship, locations)
        while valid_ship(computer_board, ship, loc) == False:
            loc = helper.choose_ship_location(computer_board, ship, locations)

        # put the ship in the place
        for i in range(ship):
            computer_board[loc[0] + i][loc[1]] = helper.SHIP

    return computer_board

def valid_torpedo(board, loc):

    if loc[0] >= len(board) or loc[1] >= len(board[0]):
        return False
    if loc[0] < 0 or loc[1] < 0:
        return False
    if board[loc[0]][loc[1]] != helper.WATER:
        return False
    return True

def torpedo_target(pov_computer_board):
    inp_torpedo = helper.get_input("Enter torpedo target location: ").upper()
    while helper.is_cell_name(inp_torpedo) is False:
        helper.show_msg("Location not valid!")
        inp_torpedo = helper.get_input("Enter torpedo target location: ").upper()

    loc_torpedo = cell_name_to_loc(inp_torpedo)

    while helper.is_cell_name(inp_torpedo) is False or valid_torpedo(pov_computer_board, loc_torpedo) is False:
        helper.show_msg("Location not valid!")
        inp_torpedo = helper.get_input("Enter torpedo target location: ").upper()
        if helper.is_cell_name(inp_torpedo) is True:
            loc_torpedo = cell_name_to_loc(inp_torpedo)

    return loc_torpedo

def main():
    retry = "Y"

    if helper.NUM_ROWS == 0 or helper.NUM_COLUMNS == 0:
        retry = "N"

    while retry == "Y":
        computer_board = create_computer_board(helper.NUM_ROWS, helper.NUM_COLUMNS, helper.SHIP_SIZES)
        player_board = create_player_board(helper.NUM_ROWS, helper.NUM_COLUMNS, helper.SHIP_SIZES)
        if player_board == False:
            retry = "N"
            break

        pov_computer_board = init_board(helper.NUM_ROWS, helper.NUM_COLUMNS)

        end_game = False

        if helper.SHIP_SIZES == ():
            end_game = True

        while end_game == False:
            num_ships_player = 0
            num_ships_computer = 0
            helper.show_board(player_board, pov_computer_board)

            #player torpedo target
            loc_player_target = torpedo_target(pov_computer_board)

            # computer torpedo target
            available_target = []
            for row in range(len(player_board)):
                for column in range(len(player_board[0])):
                    if player_board[row][column] != helper.HIT_WATER and player_board[row][column] != helper.HIT_SHIP:
                        available_target.append((row, column))

            loc_computer_target = helper.choose_torpedo_target(player_board, available_target)

            #player hit
            if computer_board[loc_player_target[0]][loc_player_target[1]] == helper.SHIP:
                pov_computer_board[loc_player_target[0]][loc_player_target[1]] = helper.HIT_SHIP
                computer_board[loc_player_target[0]][loc_player_target[1]] = helper.HIT_SHIP
            if computer_board[loc_player_target[0]][loc_player_target[1]] == helper.WATER:
                pov_computer_board[loc_player_target[0]][loc_player_target[1]] = helper.HIT_WATER
                computer_board[loc_player_target[0]][loc_player_target[1]] = helper.HIT_WATER

            # computer hit
            if player_board[loc_computer_target[0]][loc_computer_target[1]] == helper.SHIP:
                player_board[loc_computer_target[0]][loc_computer_target[1]] = helper.HIT_SHIP
            if player_board[loc_computer_target[0]][loc_computer_target[1]] == helper.WATER:
                player_board[loc_computer_target[0]][loc_computer_target[1]] = helper.HIT_WATER

            #num ships in player board
            for row in range(len(player_board)):
                for column in range(len(player_board[0])):
                    if player_board[row][column] == helper.SHIP:
                        num_ships_player += 1

            #num ships in computer board
            for row in range(len(computer_board)):
                for column in range(len(computer_board[0])):
                    if computer_board[row][column] == helper.SHIP:
                        num_ships_computer += 1

            #Mach result
            if num_ships_player == 0 and num_ships_computer == 0:
                helper.show_board(player_board, pov_computer_board)
                helper.show_msg("Drew")
                end_game = True
            elif num_ships_computer == 0:
                helper.show_board(player_board, pov_computer_board)
                helper.show_msg("You won!! ;)")
                end_game = True
            elif num_ships_player == 0:
                helper.show_board(player_board, pov_computer_board)
                helper.show_msg("You lost!! :(")
                end_game = True
            else:
                end_game = False

        retry = helper.get_input("Would you like to play again? (y/n): ").upper()
        while retry.upper() != "Y" and retry.upper() != "N":
            retry = helper.get_input("did you want to play again? (y/n)")

if __name__ == "__main__":
    #main()
    helper.show_board(create_player_board(2, 3, (2, 2, 2)))

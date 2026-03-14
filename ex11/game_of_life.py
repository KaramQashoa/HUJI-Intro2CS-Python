import numpy

def game_of_life(board:numpy.ndarray, gen_num: int) -> numpy.ndarray:
    kernel = numpy.array([[1, 1, 1],
                          [1, 0, 1],
                          [1, 1, 1]])
    board = board.copy()
    rows, cols = board.shape

    for x in range(gen_num):
        padded = numpy.pad(board, 1)
        next_gen = board.copy()

        for i in range(rows):
            for j in range(cols):

                window = padded[i:i + 3, j:j + 3]
                neighbors = numpy.sum(window * kernel)
                cell = board[i, j]

                if cell == 1:
                    if neighbors < 2 or neighbors > 3:
                        next_gen[i, j] = 0
                    else:
                        next_gen[i, j] = 1
                else:
                    if neighbors == 3:
                        next_gen[i, j] = 1
                    else:
                        next_gen[i, j] = 0

        board = next_gen

    return board

def game_of_life_kernel(board:numpy.ndarray, kernel:numpy.ndarray, gen_num: int,
     life_threshold=2, overcrowding_threshold=4) -> numpy.ndarray:
    board = board.copy()
    rows, cols = board.shape

    pad_h = kernel.shape[0] // 2
    pad_w = kernel.shape[1] // 2

    for _ in range(gen_num):
        padded = numpy.pad(board, ((pad_h, pad_h), (pad_w, pad_w)), mode='constant')
        next_gen = board.copy()

        for i in range(rows):
            for j in range(cols):
                window = padded[i:i + kernel.shape[0], j:j + kernel.shape[1]]
                neighbors = numpy.sum(window * kernel)

                if neighbors < life_threshold or neighbors > overcrowding_threshold:
                    next_gen[i, j] = 0
                elif neighbors > life_threshold and neighbors <= overcrowding_threshold:
                    next_gen[i, j] = 1
                else:
                    next_gen[i, j] = board[i, j]

        board = next_gen

    return board




kernel = numpy.array([
    [0, 1, 0],
    [1, 0, 1],
    [1, 1, 0]])
life_threshold = 1
overcrowding_threshold = 5
board = numpy.array([
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 0],
    [0, 0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0, 0],
    [0, 0, 0, 0, 0, 0]])
gen_num = 3
print( game_of_life_kernel(board,kernel,gen_num, life_threshold, overcrowding_threshold))


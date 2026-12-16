import numpy as np

def off_by_one(v1):
    size = len(v1)
    matrix1 = np.zeros((size, size, 2)) + v1
    matrix2 = np.ones_like(matrix1) * v1[:, None, :]
    return matrix1, matrix2

def dist(m, n):
    return np.sum(np.abs(m - n), axis=-1)

def go_group_liberties(board: list, row: int, col: int) -> tuple:
    board = np.asarray(board)
    item = board[row, col]
    if item == 0:
        return [], []

    valid_coordinates = np.argwhere(board == item)

    m, n = off_by_one(valid_coordinates)
    adj = (dist(m, n) == 1)

    start_idx = np.where((valid_coordinates == [row, col]).all(axis=1))[0][0]
    reachable = np.zeros(len(valid_coordinates), dtype=bool)
    reachable[start_idx] = True

    while True:

        next_reachable = reachable | (adj @ reachable)
        if np.array_equal(next_reachable, reachable):
            break
        reachable = next_reachable

    group_coords = valid_coordinates[reachable]

    liberty_coordinates = np.argwhere(board == 0)
    if len(liberty_coordinates) == 0:
        return group_coords.tolist(), []

    mat = np.sum(
        np.abs(liberty_coordinates[None, :, :] - group_coords[:, None, :]),
        axis=-1)

    has_adjacent_stone = np.any(mat == 1, axis=0)
    out2 = liberty_coordinates[has_adjacent_stone]


    return group_coords.tolist(), out2.tolist()
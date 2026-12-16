import collections
import sys

ADJ_8 = ((-1, -1), (-1, 0), (-1, 1), (0, -1), (0,1), (1,-1), (1,0), (1,1))
ADJ_4 = ((-1, 0), (1, 0), (0, -1), (0, 1))


def o():
    with open(f"inputs/{sys.argv[0][:-3]}.txt", "r") as f:
        return f.read()


def default_grid(grid, default):
    """
    Turns a 2d array 'grid' into a default dict. `default` is a lambda
    grid: [[1, 2, 3, 4], [3, 4, 5, 6]]

    Coords are in (y, x)
    """
    return collections.defaultdict(default, {(i,j): grid[i][j] for i in range(len(grid)) for j in range(len(grid[0]))})
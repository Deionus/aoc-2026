from lib.runner import go
from lib.utils import default_grid

OBSTRUCTION = "#"
DAMAGED_TRACE = "."
VERTICAL_TRACE = "|"
HORIZONTAL_TRACE = "-"
BR_TRACE = "F"
BL_TRACE = "7"
TR_TRACE = "L"
TL_TRACE = "J"

VALID_ABOVE = {DAMAGED_TRACE, VERTICAL_TRACE, BR_TRACE, BL_TRACE}
VALID_BELOW = {DAMAGED_TRACE, VERTICAL_TRACE, TR_TRACE, TL_TRACE}
VALID_LEFT = {DAMAGED_TRACE, HORIZONTAL_TRACE, BR_TRACE, TR_TRACE}
VALID_RIGHT = {DAMAGED_TRACE, HORIZONTAL_TRACE, BL_TRACE, TL_TRACE}

BASE_COST = {
    VERTICAL_TRACE: 2,
    HORIZONTAL_TRACE: 3,
    BR_TRACE: 5,
    BL_TRACE: 7,
    TR_TRACE: 11,
    TL_TRACE: 13
}

def valid_pieces(coord, grid):
    valid = []
    y, x = coord

    connects_above = grid[(y-1, x)] in {VERTICAL_TRACE, BR_TRACE, BL_TRACE}
    connects_below = grid[(y+1, x)] in {VERTICAL_TRACE, TR_TRACE, TL_TRACE}
    connects_left = grid[(y, x-1)] in {HORIZONTAL_TRACE, BR_TRACE, TR_TRACE}
    connects_right = grid[(y, x+1)] in {HORIZONTAL_TRACE, BL_TRACE, TL_TRACE}

    forced = { # T, B, L, R
        (1, 1, 0, 0): VERTICAL_TRACE,
        (0, 0, 1, 1): HORIZONTAL_TRACE,
        (0, 1, 0, 1): BR_TRACE,
        (0, 1, 1, 0): BL_TRACE,
        (1, 0, 0 ,1): TR_TRACE,
        (1, 0, 1, 0): TL_TRACE
    }

    if (connects_above, connects_below, connects_left, connects_right) in forced:
        return [forced[(connects_above, connects_below, connects_left, connects_right)]]

    if grid[(y-1, x)] in VALID_ABOVE and grid[(y+1, x)] in VALID_BELOW:
        valid.append(VERTICAL_TRACE)

    if grid[(y, x-1)] in VALID_LEFT and grid[(y, x+1)] in VALID_RIGHT:
        valid.append(HORIZONTAL_TRACE)

    if grid[(y+1, x)] in VALID_BELOW and grid[(y, x+1)] in VALID_RIGHT:
        valid.append(BR_TRACE)

    if grid[(y+1, x)] in VALID_BELOW and grid[(y, x-1)] in VALID_LEFT:
        valid.append(BL_TRACE)

    if grid[(y-1, x)] in VALID_ABOVE and grid[(y, x+1)] in VALID_RIGHT:
        valid.append(TR_TRACE)

    if grid[(y-1, x)] in VALID_ABOVE and grid[(y, x-1)] in VALID_LEFT:
        valid.append(TL_TRACE)

    return valid


def process(input: str):
    grid = [list(l) for l in input.split("\n")]
    grid = default_grid(grid, lambda: OBSTRUCTION)

    return grid


def part1(input):
    grid = input
    coords = list(grid)

    did_fix = True
    while did_fix:
        did_fix = False
        for c in coords:
            if grid[c] == DAMAGED_TRACE:
                valid = valid_pieces(c, grid)
                if len(valid) == 1:
                    did_fix = True
                    grid[c] = valid[0]

    time_to_print = 0
    for c in coords:
        tile = grid[c]
        if tile in BASE_COST:
            y, x = c
            time_to_print += BASE_COST[tile] * (1 + y + (1000*x))

    return time_to_print


def part2(input):
    return 0


go(process, part1, part2)
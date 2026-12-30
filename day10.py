from lib.runner import go
from lib.utils import ADJ_4, default_grid

PATH = "."
CRYSTAL = "#"
ROBOT = "@"
SHELTER = "S"


# BFS from a starting coord to a shelter
def bfs(start, region):
    dist = 1

    seen = {start}
    search = [start]
    while search:
        print(search)
        next = []

        for coord in search:
            for delta in ADJ_4:
                new = (coord[0]+delta[0], coord[1]+delta[1])
                if region[new] == SHELTER:
                    return dist

                if region[new] == PATH and new not in seen:
                    seen.add(new)
                    next.append(new)

        dist +=1
        search = next

    return -1


def process(input: str):
    return [default_grid([list(l) for l in region.split("\n")], lambda: CRYSTAL) for region in input.split("\n\n")]


def part1(input):
    total_min = 1

    for region in input:
        coords = list(region)
        minimum_moves = 0

        for coord in coords:
            if region[coord] == ROBOT:
                m = bfs(coord, region)
                assert m > 0, "Did not find a valid path"
                minimum_moves += m

        total_min *= minimum_moves

    return total_min


def part2(input):
    return 0


go(process, part1, part2)
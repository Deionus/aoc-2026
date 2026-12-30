from collections import defaultdict

from lib.runner import go


def process(input: str):
    return input


def part1(input):
    order = "roygbv"
    distance = 0
    for next in input:
        distance += 1
        while order[distance % len(order)] != next:
            distance += 1

    return distance


def part2(input):
    d = defaultdict(int)
    for c in input:
        d[c] += 1

    new = ""
    for c in "rvbgyo":
        if d[c] > 0:
            new += c * d[c]

    return part1(new)


go(process, part1, part2)

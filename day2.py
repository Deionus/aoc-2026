from collections import defaultdict

from runner import go


def process(input: str):
    return input


def part1(input):
    order = "roygbv"

    pos = 0
    distance = 0

    for next in input:
        pos += 1
        distance += 1

        if pos >= len(order):
            pos = pos % len(order)

        while order[pos] != next:
            pos += 1
            distance += 1

            if pos >= len(order):
                pos = pos % len(order)

    return distance


def part2(input):
    d = defaultdict(int)

    for c in input:
        d[c] += 1

    new = ""

    for c in "rvbgyo":
        if d[c] > 0:
            new += c * d[c]

    res = part1(new)

    return res


go(process, part1, part2)
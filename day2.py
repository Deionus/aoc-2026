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
    return 0


go(process, part1, part2)
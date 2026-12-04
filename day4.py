import textwrap

from runner import go


def process(input: str):
    return input.split("\n")


def part1(input):
    def count_instructions(barcode: str):
        for l in range(1, len(barcode)):
            w = [s.ljust(l, "?") for s in textwrap.wrap(barcode, l)]
            w = [list(s) for s in w]
            w = list(zip(*w))
            w = ["".join(a).replace("?", "") for a in w]

            if all(len(set(s)) < 2 for s in w):
                return l

        return len(barcode)

    return sum(count_instructions(barcode) for barcode in input)


def part2(input):
    return 0


go(process, part1, part2)


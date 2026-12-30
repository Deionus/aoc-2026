import textwrap
from itertools import zip_longest

from lib.runner import go


def process(input: str):
    return input.split("\n")


def count_instructions(barcode: str):
    for l in range(1, len(barcode)):
        if all(len(set(s)) < 2 for s in ["".join(a).replace("?", "") for a in list(zip_longest(*textwrap.wrap(barcode, l), fillvalue="?"))]):
            return l

    return len(barcode)


def part1(input):
    return sum(count_instructions(barcode) for barcode in input)


def part2(input):
    return count_instructions("".join(input))


go(process, part1, part2)

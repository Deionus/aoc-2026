import textwrap
from itertools import zip_longest

from lib.runner import go


def process(input: str):
    return input.split("\n")


# Ugly one liner for fun. Very slow
def count_instructions(barcode: str):
    for l in range(1, len(barcode)):
        if all(len(set(s)) < 2 for s in ["".join(a).replace("?", "") for a in list(zip_longest(*textwrap.wrap(barcode, l), fillvalue="?"))]):
            return l

    return len(barcode)


# Faster method, much better runtime
def count_instructions_2(barcode: str):
    for l in range(1, len(barcode)):
        for s in range(l):
            good = True

            valid = None
            for i in range(s, len(barcode), l):
                c = barcode[i]
                if c == "?":
                    continue

                if valid is None:
                    valid = c
                elif c != valid:
                    good = False
                    break

            if not good:
                break

        if good:
            return l

    return len(barcode)


def part1(input):
    return sum(count_instructions_2(barcode) for barcode in input)


def part2(input):
    return count_instructions_2("".join(input))


go(process, part1, part2)

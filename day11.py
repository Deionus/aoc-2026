from lib.runner import go


def process(input: str):
    return input.split("\n")


def part1(input):

    acc = 2026

    for instruction in input:
        instruction = instruction.replace("acc = ", "")
        if "if" in instruction:
            instruction += " else acc"

        acc = eval(instruction)

    return acc


def part2(input):
    return 0


go(process, part1, part2)
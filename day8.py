from lib.runner import go


def process(input: str):
    seed, start, len = input.split("\n")

    seed = seed.replace("Seed: ", "")
    start = int(start.replace("Password start: ", ""))
    len = int(len.replace("Password length: ", ""))

    return seed, start, len


def part1(input):
    seed, pw_start, pw_len = input

    target_len = (pw_start-1)+pw_len

    n = 1
    while len(seed) < target_len:
        substr = seed[n-1:n+n-1][::-1]
        seed += substr
        n += 1

    return seed[pw_start-1:pw_len+pw_start-1]


def part2(input):
    return 0


go(process, part1, part2)
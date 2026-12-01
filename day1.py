from runner import go


def process(input: str):
    return [int(n) for n in input.split("\n")]



def part1(input):
    d = {}
    for item in input:
        if item not in d:
            d[item] = 1
        else:
            d[item] += 1

    s = sorted(d.values(), reverse=True)
    m1 = s[0]
    m2 = s[1]
    m3 = s[2]

    t = 1
    for k, v in d.items():
        if v == m1 or v == m2 or v == m3:
            t *= k

    return t


def part2(input):
    d = {}
    for item in input:
        if item not in d:
            d[item] = 1
        else:
            d[item] += 1

    s = sorted(d.values())
    m1 = s[0]
    m2 = s[1]
    m3 = s[2]

    t = 1
    for k, v in d.items():
        if v == m1 or v == m2 or v == m3:
            t *= k

    return t


go(process, part1, part2)
from lib.runner import go


def process(input: str):
    buttons = input.split(" ")
    return buttons


def transform(n: int, op: str):
    if op == "[bksp]":
        n = n // 10
    elif op == "[oct]":
        n = int(f"{n:o}")
    elif "->" in op:
        op = op.strip("[]")
        op = op.split("->")

        ns = str(n)
        ns = ns.replace(op[0], op[1])

        n = int(ns)
    elif "/" in op:
        op = op.strip("[]/")
        div = int(op)
        n //= div
    elif "*" in op:
        op = op.strip("[]*")
        mult = int(op)
        n *= mult
    else:
        op = op.strip("[]")
        n *= 10
        n += int(op)
    
    return n


def part1(input):
    reachable = set()
    for b1 in input:
        for b2 in input:
            for b3 in input:
                n = 0

                n = transform(n, b1)
                reachable.add(n)
                n = transform(n, b2)
                reachable.add(n)
                n = transform(n, b3)
                reachable.add(n)

    return sum(reachable)


def part2(input):
    found = set()

    search = [0]
    while search:
        next = []
        for n in search:
            for b in input:
                new = transform(n, b)

                if len(str(new)) > 4:
                    new = n

                if new not in found:
                    found.add(new)
                    next.append(transform(n, b))

        search = next

    return sum(found)

go(process, part1, part2)
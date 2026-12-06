from collections import defaultdict

from runner import go


def process(input: str):
    return input.split("\n")


def part1(input):
    adj = defaultdict(set)
    for line in input:
        s, dl = line.split("-")
        for d in dl.split(","):
            adj[s].add(d)
            adj[d].add(s)

    corners = set()
    for s, dl in adj.items():
        if len(dl) == 2:
            corners.add(s)

    def bfs(start):
        seen = {start}
        search = [start]
        while search:
            next = []
            if (corners & set(search)) == corners:
                return True

            for n in search:
                for t in adj[n]:
                    if t not in seen:
                        seen.add(t)
                        next.append(t)

            search = next

        return False

    for s in adj:
        if bfs(s):
            return s

    return -1


def part2(input):
    return 0


go(process, part1, part2)
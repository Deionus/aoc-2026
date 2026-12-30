from collections import defaultdict

from lib.runner import go
from lib.utils import ADJ_4


def process(input: str):
    lines = input.split("\n")

    adj = defaultdict(set)
    for line in lines:
        s, dl = line.split("-")
        for d in dl.split(","):
            adj[s].add(d)
            adj[d].add(s)

    return adj


def find(start: str, targets: set, adj: defaultdict):
    dist = 0

    seen = {start}
    search = [start]
    while search:
        next = []
        if (targets & set(search)) == targets:
            return dist

        for n in search:
            for t in adj[n]:
                if t not in seen:
                    seen.add(t)
                    next.append(t)

        dist +=1
        search = next

    return -1


def part1(adj: defaultdict):
    corners = set()
    for s, dl in adj.items():
        if len(dl) == 2:
            corners.add(s)

    for s in adj:
        if find(s, corners, adj) > -1:
            return s

    return -1


def part2(adj: defaultdict):
    ## Test
    # c1 = (11,20)
    # c2 = (10,22)
    # c3 = (12,20)
    # target = {'7'}

    c1 = (47, 30)
    c2 = (29, 59)
    c3 = (56, 35)
    target = {'2026'}

    d1 = find('1', target, adj)
    d2 = find('2', target, adj)
    d3 = find('3', target, adj)

    def bfs(start, depth):
        seen = {start}
        search = [start]

        while depth > 0:
            next = []
            for n in search:
                for t in ADJ_4:
                    new = (n[0]+t[0], n[1]+t[1])
                    if new not in seen:
                        seen.add(new)
                        next.append(new)

            depth -= 1
            search = next

        return search

    n1 = set(bfs(c1, d1))
    n2 = set(bfs(c2, d2))
    n3 = set(bfs(c3, d3))

    return n1 & n2 & n3

# Manually calculated 46, 56 via graphviz...
# That point was in the set, but wasn't the only point in the set so more work needs to be done
# in the code to narrow it down.

go(process, part1, part2)
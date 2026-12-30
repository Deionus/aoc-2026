from collections import defaultdict

from lib.runner import go


def process(input: str):
    lines = input.split("\n")

    instruction_map = {}
    dependency_graph = {}

    for line in lines:
        if "is at" in line:
            target, coords = line.split(" is at ")
            x, y = coords.split(",")

            instruction_map[target] = (int(x), int(y))
            dependency_graph[target] = []
        elif "is between" in line:
            target, rest = line.split(" is between ")
            a, b = rest.split(" and ")

            instruction_map[target] = ()
            dependency_graph[target] = [a, b]
        else:
            target, rest = line.split(" is ")
            delta, dest = rest.split(" from ")
            x, y = delta.split(",")

            instruction_map[target] = (int(x), int(y))
            dependency_graph[target] = [dest]

    return (instruction_map, dependency_graph)


def part1(input):
    # Need a graph from SHOVEL up to terminating instructions
    # Can use a stack to resolve instructions in order probably

    instruction_map, dependency_graph = input

    def between(p1, p2):
        x = (p1[0]+p2[0])//2
        y = (p1[1]+p2[1])//2
        return (x, y)

    def delta(p1, p2):
        return (p1[0]+p2[0], p1[1]+p2[1])

    def recurse(node):
        deps = dependency_graph[node]

        if len(deps) == 2:
            return between(recurse(deps[0]), recurse(deps[1]))
        if len(deps) == 1:
            return delta(recurse(deps[0]), instruction_map[node])
        if len(deps) == 0:
            return instruction_map[node]

    return recurse("SHOVEL")


def part2(input):
    return 0


go(process, part1, part2)
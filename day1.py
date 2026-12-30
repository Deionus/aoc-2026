import heapq
from collections import defaultdict
from math import prod

from lib.runner import go


def process(input: str):
    nums = [int(n) for n in input.split("\n")]
    d = defaultdict(int)
    for item in nums:
        d[item] += 1

    return d


def part1(input: defaultdict):
    return prod(x for _, x in heapq.nlargest(3, [(v, k) for k, v in input.items()]))


def part2(input: defaultdict):
    return prod(x for _, x in heapq.nsmallest(3, [(v, k) for k, v in input.items()]))


go(process, part1, part2)

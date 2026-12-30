import sys
import time
from contextlib import contextmanager


@contextmanager
def timer(label):
    start = time.perf_counter_ns()
    try:
        yield
    finally:
        elapsed_ms = (time.perf_counter_ns() - start) / 1_000_000
        print(f"{label} completed in {elapsed_ms:.5f}ms")


def go(process, part1, part2):
    run_tests = "--no-test" not in sys.argv
    run_actual = "--test" not in sys.argv

    actual = sys.argv[0][:-3]
    test = actual.replace("day", "test")

    with open(f"inputs/{actual}.txt", "r") as f:
        actual = f.read().strip("\n")

    with open(f"inputs/{test}.txt", "r") as f:
        test = f.read().strip("\n")

    if run_tests:
        processed_test = process(test)

    if run_actual:
        processed_actual = process(actual)

    results = []

    if run_tests:
        with timer("Part1 - Test"):
            r = part1(processed_test)

        print(r)
        results.append(r)
    
    if run_actual:
        with timer("Part1 - Actual"):
            r = part1(processed_actual)

        print(r)
        results.append(r)

    if run_tests:
        with timer("Part2 - Test"):
            r = part2(processed_test)
        
        print(r)
        results.append(r)
    
    if run_actual:
        with timer("Part2 - Actual"):
            r = part2(processed_actual)

        print(r)
        results.append(r)

    return results


def test(process, part1, part2, expected):
    res = go(process, part1, part2)

    for a, b in zip(res, expected):
        if b is not None:
            assert a == b, f"Expected: {b} -- Actual: {a}"

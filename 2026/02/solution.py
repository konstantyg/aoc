#!/usr/bin/env python3
#      --- Day 2: Fulminating Farmland ---
#   https://adventofcode.com/2026/day/2


from collections import Counter


pattern = "roygbv"
N = len(pattern)
IDX = {c: i for i, c in enumerate(pattern)}


def part1(data: str) -> int:
    pos = 0
    dist = 0
    for x in data:
        i = IDX[x]
        dist += (i - pos - 1) % N + 1
        pos = i
    return dist


def part2(data: str) -> int:
    # Greedy: from the current colour, jump to the farthest colour still present
    # (a full lap for the same colour), then emit all of it; each repeat costs a lap.
    remaining = {IDX[c]: n for c, n in Counter(data).items()}
    pos = 0
    dist = 0
    while remaining:
        step, i = max(((i - pos - 1) % N, i) for i in remaining)
        dist += step + 1 + N * (remaining.pop(i) - 1)
        pos = i
    return dist


def main(input_data: str):
    return part1(input_data), part2(input_data)


def test_solution():
    assert part1("obbvb") == 16, "Invalid solution for the example input"
    assert part1("roygbv") == 11, "Invalid solution for the example input"
    assert part1("vbgyor") == 30, "Invalid solution for the example input"
    assert part1("vvvvvv") == 35, "Invalid solution for the example input"

    assert part2("rybryb") == 32, "Invalid solution for the example input"
    assert part2("vrvbvg") == 33, "Invalid solution for the example input"
    assert part2("groovyyoyo") == 55, "Invalid solution for the example input"
    assert part2("roygbvroygbvroygbv") == 103, "Invalid solution for the example input"


if __name__ == "__main__":
    from pathlib import Path
    test_solution()
    r1, r2 = main(open(Path(__file__).parent / "input").read().strip())
    print(f"P1: {r1}  P2: {r2}")

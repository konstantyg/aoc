#!/usr/bin/env python3
#      --- Day 1: Dusty Shed ---
#   https://adventofcode.com/2026/day/1

from collections import Counter
from heapq import nsmallest
from math import prod


def part1(data: list[int]) -> int:
    return prod(k for k, _ in Counter(data).most_common(3))


def part2(data: list[int]) -> int:
    c = Counter(data)
    # three least frequent values (ties broken by first appearance)
    return prod(nsmallest(3, c, key=c.__getitem__))


def parse(input_data: str) -> list[int]:
    sequence = [int(line) for line in input_data.splitlines()]
    return sequence


def main(input_data: str):
    data = parse(input_data)
    return part1(data), part2(data)


def test_solution():
    example_input = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""
    assert main(example_input) == (186276, 193050), "Invalid solution for the example input"


if __name__ == "__main__":
    from pathlib import Path

    r1, r2 = main(open(Path(__file__).parent / "input").read().strip())
    print(f"P1: {r1}  P2: {r2}")

#!/usr/bin/env python3
#      --- Day 3: Foggy Forest ---
#   https://adventofcode.com/2026/day/3

from itertools import permutations

def part1(data: list[tuple[int, int]]) -> int:
    s = set(data)
    f = set()
    for (x1, y1), (x2, y2) in permutations(s, 2):
        if x1 >= x2 or y1 >= y2:
            continue
        if x2-x1 != y2-y1:
            continue
        if (x1, y2) in s and (x2, y1) in s:
            f.add(((x1, y1), (x2, y2)))
    return len(f)


def part2(data: list[tuple[int, int]]) -> int:
    s = set(data)
    f = set()
    for (x1, y1), (x2, y2) in permutations(s, 2):
        #1 point are side of the rectangle, so we only need to check if the other two corners exist
        dx = x2 - x1
        dy = y2 - y1
        if (x1-dy, y1+dx) in s and (x2-dy, y2+dx) in s:
            f.add(tuple(sorted([(x1, y1), (x2, y2), (x1-dy, y1+dx), (x2-dy, y2+dx)])))
        if (x1+dy, y1-dx) in s and (x2+dy, y2-dx) in s:
            f.add(tuple(sorted([(x1, y1), (x2, y2), (x1+dy, y1-dx), (x2+dy, y2-dx)])))

        #2 points are diagonal corners
        # the sum of dx and dy must be even to get integer coordinates for the other two corners
        if (dx+dy) % 2 != 0:
            continue
        x3 = (x1+x2-dy)//2
        y3 = (y1+y2+dx)//2
        x4 = (x1+x2+dy)//2
        y4 = (y1+y2-dx)//2
        if (x3, y3) in s and (x4, y4) in s:
            f.add(tuple(sorted([(x1, y1), (x2, y2), (x3, y3), (x4, y4)])))
    return len(f)

def parse(input_data: str) -> list[tuple[int, int]]:
    sequence = []
    for y, line in enumerate(input_data.splitlines()):
        for x, char in enumerate(line):
            if char == "#":
                sequence.append((x, y))
    return sequence


def main(input_data: str):
    data = parse(input_data)
    return part1(data), part2(data)


def test_solution():
    assert part1(parse("""#...#
.....
.....
.....
#...#
""")) == 1, "Invalid solution for the example input"

    assert part1(parse(""".#..#
.....
.....
.#..#
.....
""")) == 1, "Invalid solution for the example input"

    assert part1(parse(""".....
.....
.##..
.##..
.....
""")) == 1, "Invalid solution for the example input"
    assert part1(parse("""#.###
.##.#
##.##
.#.#.
.##.#
""")) == 1, "Invalid solution for the example input"

    assert part1(parse("""#..#
.##.
.##.
#..#""")) == 2, "Invalid solution for the example input"

    assert part1(parse("""#...#
.....
..#.#
.....
#.#.#""")) == 2, "Invalid solution for the example input"
    
    assert part1(parse("""#...#..
.......
..#...#
.......
#...#..
.......
..#...#""")) == 2, "Invalid solution for the example input"

    assert part1(parse(""".##..
.##.#
.....
#.##.
..##.
""")) == 2, "Invalid solution for the example input"

    assert part1(parse("""#.#.#
.....
#.#.#
.....
#.#.#""")) == 5, "Invalid solution for the example input"

    assert part1(parse("""#####
#####
#####
#####
#####""")) == 30, "Invalid solution for the example input"

    assert part2(parse("""#...#
.....
.....
.....
#...#""")) == 1, "Invalid solution for the example input"

    assert part2(parse(""".#...
....#
.....
#....
...#.""")) == 1, "Invalid solution for the example input"

    assert part2(parse("""..#..
.....
#...#
.....
..#..""")) == 1, "Invalid solution for the example input"

    assert part2(parse("""....#..
.......
#......
.......
......#
.......
..#....""")) == 1, "Invalid solution for the example input"

    assert part2(parse("""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""")) == 6, "Invalid solution for the example input"

    assert part2(parse("""..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""")) == 6, "Invalid solution for the example input"

    assert part2(parse("""#.###
.##.#
##.##
.#.#.
.##.#""")) == 5, "Invalid solution for the example input"

    assert part2(parse("""#######
#######
#######
#######
#######
#######
#######
""")) == 196, "Invalid solution for the example input"

if __name__ == "__main__":
    from pathlib import Path
    test_solution()
    r1, r2 = main(open(Path(__file__).parent / "input").read().strip())
    print(f"P1: {r1}  P2: {r2}")

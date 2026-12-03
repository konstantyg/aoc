#!/usr/bin/env python3
#      --- Day 3: Foggy Forest ---
#   https://adventofcode.com/2026/day/3

def part1(data: list[tuple[int, int]]) -> int:
    # Axis-aligned squares: each one is counted once, from its top-left corner.
    s = set(data)
    w = max(x for x, _ in s) + 1
    h = max(y for _, y in s) + 1
    count = 0
    for x, y in s:
        for d in range(1, min(w - x, h - y)):
            if (x + d, y) in s and (x, y + d) in s and (x + d, y + d) in s:
                count += 1
    return count


def part2(data: list[tuple[int, int]]) -> int:
    # Every square has exactly one directed edge (a, b) with a > 0, b >= 0 when walked
    # in a fixed rotational direction, so counting (corner, edge) matches counts each
    # square once -- no need to build and deduplicate sorted corner tuples.
    s = set(data)
    count = 0
    for x1, y1 in s:
        for x2, y2 in s:
            a = x2 - x1
            b = y2 - y1
            if a > 0 and b >= 0 and (x1 - b, y1 + a) in s and (x2 - b, y2 + a) in s:
                count += 1
    return count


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

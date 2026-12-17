import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # repo root

import Modules.aoc_io

# base template for 2026 solutions
def load_inputs(file_name: str) -> list[list[str]]:
    lines = Modules.aoc_io.read_input(2026, 3, file_name).splitlines()
    return [list(line) for line in lines]

def bounds_check(grid: list[list[str]], row: int, col1: int, col2: int) -> bool: 
    if col1 >= col2: 
        raise Exception("Hey stupid col2 has to be bigger than col1")
    if col1 < 0: 
        raise Exception(f"Invalid negative column value: {col1}")
    if row >= len(grid): 
        raise Exception(f"Row {row} in a {len(grid)}-row grid is out of bounds")
    if col1 >= len(grid[0]): 
        raise Exception(f"The first column in a {len(grid[0])}-column grid can't be {col1}")
    if col2 >= len(grid[0]): 
        raise Exception(f"End column {col2} is outside the range of the grid, which has {len(grid[row])} elements")

    return True

def check_for_box(grid: list[list[str]], row: int, col1: int, col2: int) -> bool: 
    if bounds_check(grid, row, col1, col2): 
        width = col2 - col1 + 1

        row2 = row + width - 1
        if row2 >= len(grid): 
            return False

        if grid[row2][col1] == '#' and grid[row2][col2] == '#': 
            return True

    return False


def part1(file_name: str) -> int:
    grid = load_inputs(file_name)
    result = 0
    for row in range(len(grid)):
        for col1 in range(len(grid[row]) - 1): 
            if grid[row][col1] == '#': 
                for col2 in range(col1 + 1, len(grid[row])): 
                    if grid[row][col2] == '#' and check_for_box(grid, row, col1, col2): 
                        result += 1
    return result

def part2(file_name: str) -> int:
    inputs = load_inputs(file_name)
    result = 0
    return result


def main():
    result = part1("input.txt")
    print(f"Part 1 result: {result}")

    result = part2("input.txt")
    print(f"Part 2 result: {result}")


def test_load_inputs():
    file_name = "sample_1_1.txt"
    inputs = load_inputs(file_name)
    assert len(inputs) == 5
    assert len(inputs[0]) == 5
    assert inputs[0][0] == "#"
    assert inputs[0][1] == "."
    assert inputs[1][0] == "."
    assert inputs[-1][-1] == "#"



@pytest.mark.parametrize("file_name, expected", [
    ("sample_1_1.txt", 1), 
    ("sample_1_2.txt", 1), 
    ("sample_1_3.txt", 1), 
    ("sample_1_4.txt", 1), 
    ("sample_2_1.txt", 2), 
    ("sample_2_2.txt", 2), 
    ("sample_2_3.txt", 2), 
    ("sample_2_4.txt", 2), 
    ("sample_5.txt", 5), 
    ("sample_30.txt", 30)
])
def test_part1(file_name: str, expected: int):
    result = part1(file_name)
    assert expected == result


"""

def test_part2():
    expected = 0
    file_name = "sample_1_1.txt"
    result = part2(file_name)
    assert expected == result


"""
# 853 too high

if __name__ == "__main__":
    pytest.main([__file__])
    main()

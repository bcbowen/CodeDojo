import sys
from collections import Counter
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # repo root

import Modules.aoc_io


def load_inputs(file_name: str) -> list[str]:
    inputs = [
        line for line in Modules.aoc_io.read_input(2026, 1, file_name).split("\n")
    ]
    return inputs


def part1(file_name: str) -> int:
    inputs = load_inputs(file_name)
    counts = Counter(inputs)
    ordered = counts.most_common(3)
    result = 1
    for id in ordered:
        result *= int(id[0])
    return result

def part2(file_name: str) -> int:
    inputs = load_inputs(file_name)
    counts = Counter(inputs)
    ordered = counts.most_common()
    result = 1
    for i in range(3):
        id = ordered[len(ordered) - i - 1] 
        result *= int(id[0])
    return result


def main():
    result = part1("input.txt")
    print(f"Part 1 result: {result}")

    result = part2("input.txt")
    print(f"Part 2 result: {result}")


def test_load_inputs():
    file_name = "sample.txt"
    inputs = load_inputs(file_name)
    assert len(inputs) == 21
    assert inputs[0] == "57"
    assert inputs[-1] == "76"


def test_part1():
    expected = 186276
    file_name = "sample.txt"
    result = part1(file_name)
    assert expected == result


def test_part2():
    expected = 193050
    file_name = "sample.txt"
    result = part2(file_name)
    assert expected == result


if __name__ == "__main__":
    pytest.main([__file__])
    main()

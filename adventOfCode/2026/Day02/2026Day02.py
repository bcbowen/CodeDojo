import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # repo root

import Modules.aoc_io

def load_inputs(file_name: str) -> str:
    inputs = [
        line for line in Modules.aoc_io.read_input(2026, 2, file_name).split("\n")
    ]
    
    return inputs[0]

def generate_path(): 
    pos = 0
    while True: 
        steps = 'roygbv'
        yield steps[pos]
        pos = (pos + 1) % len(steps)

"""
For this problem, instead of path we pass the program, so call has to 
load the program. This facilitates testing various values without 
creating a bunch of extra sample files
"""
def part1(program: str) -> int:
    dist = 0
    gen = generate_path()
    next(gen)
    for c in program:
        step = ''
        while step != c:
            dist += 1
            step = next(gen)

    return dist

def part2(file_name: str) -> int:
    inputs = load_inputs(file_name)
    result = 0
    return result


def main():
    program = load_inputs("input.txt")
    result = part1(program)
    print(f"Part 1 result: {result}")

    result = part2("input.txt")
    print(f"Part 2 result: {result}")


def test_load_inputs():
    file_name = "sample.txt"
    expected = "vbgyor"
    inputs = load_inputs(file_name)
    assert inputs == expected

@pytest.mark.parametrize(
    "program, expected", 
    [
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35), 
    ]
)
def test_part1(program: str, expected: int):
    result = part1(program)
    assert expected == result


def test_part2():
    expected = 0
    file_name = "sample.txt"
    result = part2(file_name)
    assert expected == result

"""
A robot with program `roygbv` would travel a total distance of 11.
A robot with program `vbgyor` would travel a total distance of 30.
A robot with program `vvvvvv` would travel a total distance of 35.
"""



def test_generator(): 
    gen = generate_path()
    expected = 'roygbvroygbv'
    output = []
    for _ in range(2):
        for _ in range(6):
            output.append(next(gen))
            
    assert("".join(output) == expected)

if __name__ == "__main__":
    pytest.main([__file__])
    main()

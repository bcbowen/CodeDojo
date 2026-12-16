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



def get_max_distance_index(current_index: int, letters: list[str], distances: dict[str, list[tuple[str, int]]]) -> tuple[int, int]:
    if current_index == len(letters) - 1: 
        return (current_index, 0)

    previous_index = current_index - 1

    for letter, dist in distances[letters[previous_index]]:
        for i in range(current_index, len(letters)):
            if letters[i] == letter: 
                return (i, dist)
    return (current_index, 0)


def part2(program: str) -> tuple[int, str]:
    # look at the distance from the previous and current letter, instead of 
    # finding max distance from current letter
    # 1: r
    # 2: b -> look for r here
    
    letters = [c for c in program]
    distances = load_distances()
    # first_match = next((t for t in data if t[0] == 2), None)
    _, dist = next((d for d in distances[letters[0]] if d[0] == letters[0]), ('r', 6))
    index = 1
    while index < len(letters): 
        new_index, next_dist = get_max_distance_index(index, letters, distances)
        letters[new_index], letters[index] = letters[index], letters[new_index]
        dist += next_dist
        index += 1
    return (dist, "".join(letters))

def load_distances() -> dict[str, list[tuple[str, int]]]: 
    result = {}
    result['r'] = [('r', 6), ('v', 5), ('b', 4), ('g', 3), ('y', 2), ('o', 1)]
    result['o'] = [('o', 6), ('r', 5), ('v', 4), ('b', 3), ('g', 2), ('y', 1)]
    result['y'] = [('y', 6), ('o', 5), ('r', 4), ('v', 3), ('b', 2), ('g', 1)]
    result['g'] = [('g', 6), ('y', 5), ('o', 4), ('r', 3), ('v', 2), ('b', 1)]
    result['b'] = [('b', 6), ('g', 5), ('y', 4), ('o', 3), ('r', 2), ('v', 1)]
    result['v'] = [('v', 6), ('b', 5), ('g', 4), ('y', 3), ('o', 2), ('r', 1)]        
        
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


"""
the program rybryb could be rearranged into rrbbyy, giving a total distance of 32.

Here are a few more examples:

The program vrvbvg could be rearranged into rvvvbg, a total distance of 33.
The program groovyyoyo could be rearranged for a total distance of 55.
The program roygbvroygbvroygbv could be rearranged for a total distance of 103.
"""
@pytest.mark.parametrize(
    "program, expected_dist", 
    [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103) 
    ]
)
def test_part2_distances(program: str, expected_dist: int):
    dist, _ = part2(program)
    assert expected_dist == dist

"""
A robot with program `roygbv` would travel a total distance of 11.
A robot with program `vbgyor` would travel a total distance of 30.
A robot with program `vvvvvv` would travel a total distance of 35.
"""

"""
the program rybryb could be rearranged into rrbbyy, giving a total distance of 32.

Here are a few more examples:

The program vrvbvg could be rearranged into rvvvbg, a total distance of 33.
The program groovyyoyo could be rearranged for a total distance of 55.
The program roygbvroygbvroygbv could be rearranged for a total distance of 103.
"""
@pytest.mark.parametrize(
    "program, expected", 
    [
        ("rybryb", "rrbbyy"),
        ("vrvbvg", "rvvvbg") 
    ]
)
def test_part2_rearrangements(program: str, expected: str):
    _, result = part2(program)
    assert expected == result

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

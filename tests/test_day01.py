from day01 import parse_input, part1, part2

nums = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
]

def test_part1():
    assert part1(nums) == 186276

def test_part2():
    assert part2(nums) == 193050
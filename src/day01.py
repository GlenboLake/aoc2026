from collections import Counter
from functools import reduce
from operator import mul


def parse_input(filename):
    with open(filename) as f:
        for line in f:
            yield int(line)

def part1(nums):
    counts = Counter(nums)
    common = sorted(counts, key=counts.get, reverse=True)
    return reduce(mul, common[:3])

def part2(nums):
    counts = Counter(nums)
    common = sorted(counts, key=counts.get)
    return reduce(mul, common[:3])

if __name__ == '__main__':
    nums = list(parse_input('input/day01.txt'))
    print('Part 1:', part1(nums))
    print('Part 2:', part2(nums))

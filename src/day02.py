from pathlib import Path


def parse_input(filename):
    return Path(filename).read_text().strip()

def dist(from_, to_):
    pos = 'roygbv'
    if from_ == to_:
        return len(pos)
    return (pos.index(to_) - pos.index(from_)) % len(pos)

def part1(seq):
    total = 0
    for a, b in zip(['r', *seq], seq):
        total += dist(a, b)
    return total

def part2(seq):
    longer = sorted(seq, key='rvbgyo'.index)
    return part1(longer)

if __name__ == '__main__':
    waypoints = parse_input('input/day02.txt')
    print('Part 1:', part1(waypoints))
    print('Part 2:', part2(waypoints))
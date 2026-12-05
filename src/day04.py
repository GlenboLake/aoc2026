from itertools import count


def parse_input(filename):
    with open(filename) as f:
        return f.read().splitlines()

def parse_barcode(barcode: str):
    positions = {
        i: ch
        for i, ch in enumerate(barcode, start=1)
        if ch != '?'
    }
    for i in count(start=1):
        check: dict[int, str] = {}
        for pos, letter in positions.items():
            if check.setdefault(pos % i, letter) != letter:
                break
        else:
            return i

def part1(barcodes) -> int:
    return sum(map(parse_barcode, barcodes))

def part2(barcodes):
    return parse_barcode(''.join(barcodes))

if __name__ == '__main__':
    barcodes = parse_input('input/day04.txt')
    print('Part 1:', part1(barcodes))
    print('Part 2:', part2(barcodes))

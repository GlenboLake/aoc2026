import os.path
import re


def parse_input(filename):
    if os.path.exists(filename):
        with open(filename) as f:
            text = f.read()
    else:
        text = filename

    def parse_step(step):
        return [
            int(piece) if piece.isdigit() else piece
            for piece in re.split(r'\b', step)
            if piece
        ]

    return [
        parse_step(s[1:-1])
        for s in text.split()
    ]

def press_button(display: int, button: list[int | str]):
    match button:
        case ['bksp']:
            return display // 10
        case ['oct']:
            return int(oct(display)[2:])
        case ['*', int(a)]:
            return display * a
        case ['/', int(a)]:
            return display // a
        case [int(a), '->', int(b)]:
            return int(str(display).replace(str(a), str(b)))
        case [int(a)]:
            return 10 * display + a


def part1(buttons: list):
    results: set[int] = {0}
    prev_display: set[int] = {0}

    for _ in range(3):
        presses: set[int] = set()
        for button in buttons:
            for d in prev_display:
                presses.add(press_button(d, button))
        prev_display = presses
        results.update(presses)

    return sum(results)

def part2(buttons: list):
    results: set[int] = {0}
    prev_display: set[int] = {0}

    while True:
        presses: set[int] = set()
        for button in buttons:
            for d in prev_display:
                result = press_button(d, button)
                if result > 9999:
                    presses.add(d)
                else:
                    presses.add(result)
        # Break if there are no new values
        if not presses - results:
            break
        prev_display = presses
        results.update(presses)
    return sum(results)

if __name__ == '__main__':
    buttons = parse_input('input/day05.txt')
    print('Part 1:', part1(buttons))
    print('Part 2:', part2(buttons))

import pytest

from day05 import parse_input, part1, part2, press_button


def test_parse_input():
    inputs = '[9] [*9] [/2] [1->9] [oct] [bksp]'
    expected = [
        [9],
        ['*', 9],
        ['/', 2],
        [1, '->', 9],
        ['oct'],
        ['bksp'],
    ]
    assert parse_input(inputs) == expected

@pytest.mark.parametrize(
    ('button', 'current', 'expected'),
    [
        pytest.param([3], 0, 3, id='set digit'),
        pytest.param([3], 3, 33, id='add digit'),
        pytest.param(['*', 11], 0, 0, id='multiply 0'),
        pytest.param(['*', 11], 123, 1353, id='multiply'),
        pytest.param(['/', 7], 118, 16, id='divide (118)'),
        pytest.param(['/', 7], 16, 2, id='divide (16)'),
        pytest.param([1, '->', 8], 101, 808, id='sub 1'),
        pytest.param([0, '->', 8], 0, 8, id='sub 0'),
        pytest.param(['oct'], 123, 173, id='oct 123'),
        pytest.param(['oct'], 173, 255, id='oct 173'),
        pytest.param(['bksp'], 26, 2, id='backspace'),
        pytest.param(['bksp'], 2, 0, id='backspace to 0'),
        pytest.param(['bksp'], 0, 0, id='backspace 0'),
    ],
)
def test_press_button(button, current, expected):
    assert press_button(current, button) == expected

def test_part1():
    buttons = [
        [9],
        ['*', 9],
        ['/', 2],
        [1, '->', 9],
        ['oct'],
        ['bksp'],
    ]
    assert part1(buttons) == 4268

def test_part2():
    buttons = [
        [9],
        ['*', 9],
        ['/', 2],
        [1, '->', 9],
        ['oct'],
        ['bksp'],
    ]
    assert part2(buttons) == 35332647

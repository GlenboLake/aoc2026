import pytest

from day02 import *


@pytest.mark.parametrize(
    ('sequence', 'expected'),
    [
        ('roygbv', 11),
        ('vbgyor', 30),
        ('vvvvvv', 35),
    ]
)
def test_part1(sequence, expected):
    assert part1(sequence) == expected

@pytest.mark.parametrize(
    ('sequence', 'expected'),
    [
        ('rybryb', 32),
        ('vrvbvg', 33),
        ('groovyyoyo', 55),
        ('roygbvroygbvroygbv', 103),
    ],
)
def test_part2(sequence, expected):
    assert part2(sequence) == expected

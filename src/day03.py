import os.path
from collections.abc import Collection
from typing import Callable

Tree = tuple[int, int]
Forest = set[Tree]

def parse_input(filename) -> Forest:
    if os.path.exists(filename):
        with open(filename) as f:
            text = f.read()
    else:
        text = filename

    return {
        (r, c)
        for r, row in enumerate(text.splitlines())
        for c, ch in enumerate(row)
        if ch == '#'
    }

def solve(trees: Forest, neighbor_finder: Callable[[Forest, Tree], Collection[Tree]]) -> int:
    count = 0
    for tree in trees:
        r1, c1 = tree
        for r2, c2 in neighbor_finder(trees, tree):
            dr, dc = r2 - r1, c2 - c1
            r3, c3 = r1 + dc, c1 - dr
            r4, c4 = r3 + dr, c3 + dc
            if (r3, c3) in trees and (r4, c4) in trees:
                count += 1
    return count

def part1(trees):
    def search(forest: Forest, tree: Tree):
        return {
            (r, c)
            for r, c in forest
            if r == tree[0] and c > tree[1]
        }

    return solve(trees, search)

def part2(trees):
    def search(forest: Forest, tree: Tree):
        return {
            (r, c)
            for r, c in forest
            if r >= tree[0] and c > tree[1]
        }

    return solve(trees, search)


if __name__ == '__main__':
    trees = parse_input('input/day03.txt')
    print('Part 1:', part1(trees))
    print('Part 2:', part2(trees))

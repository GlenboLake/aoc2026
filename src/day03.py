import os.path

def parse_input(filename):
    if os.path.exists(filename):
        with open(filename) as f:
            text = f.read()
    else:
        text = filename

    return [
        (r, c)
        for r, row in enumerate(text.splitlines())
        for c, ch in enumerate(row)
        if ch == '#'
    ]

def part1(trees):
    def get_trees_in_row():
        nonlocal i, tree, trees
        for other_tree in trees[i + 1:]:
            if other_tree[0] != tree[0]:
                return
            yield other_tree

    count = 0
    for i, tree in enumerate(trees):
        r, c = tree
        for r2, c2 in get_trees_in_row():
            size = c2 - c
            if (r + size, c) in trees and (r + size, c2) in trees:
                count += 1

    return count

def part2(trees):
    count = 0
    for r1, c1 in trees:
        for r2, c2 in trees:
            # Only consider trees that are right and equal/below tree1
            if r2 < r1 or c2 <= c1:
                continue
            dr, dc = r2 - r1, c2 - c1
            r3, c3 = r1 + dc, c1 - dr
            r4, c4 = r3 + dr, c3 + dc
            if (r3, c3) in trees and (r4, c4) in trees:
                count += 1
    return count


if __name__ == '__main__':
    trees = parse_input('input/day03.txt')
    print('Part 1:', part1(trees))
    print('Part 2:', part2(trees))

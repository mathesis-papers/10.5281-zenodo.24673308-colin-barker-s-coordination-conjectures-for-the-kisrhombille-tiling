"""Enumerate distance shells in the triangular-lattice simplex graph."""
from collections import Counter
from itertools import combinations


DELTAS = ((1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1))
RADIUS = 40


def neighbors(simplex):
    for corner in simplex:
        x_coord, y_coord = corner
        if len(simplex) > 1:
            yield frozenset((corner,))
        for dx, dy in DELTAS:
            edge = frozenset((corner, (x_coord + dx, y_coord + dy)))
            if simplex < edge or edge < simplex:
                yield edge
        for first, second in combinations(DELTAS, 2):
            delta = tuple(a - b for a, b in zip(first, second))
            if delta in DELTAS:
                face = frozenset((corner, (x_coord + first[0], y_coord + first[1]),
                                  (x_coord + second[0], y_coord + second[1])))
                if simplex < face:
                    yield face


def expected_shell(root_type, radius):
    if radius == 0:
        return tuple(int(root_type == size) for size in (1, 2, 3))
    if radius % 2 == 0:
        k_index = radius // 2
        return {1: (6*k_index, 6*k_index, 0),
                2: (2*k_index, 10*k_index, 8*k_index),
                3: (0, 12*k_index, 12*k_index)}[root_type]
    k_index = radius // 2
    if root_type == 2:
        return (4*k_index+2, 8*k_index+4 if k_index else 0, 4*k_index+2)
    return {1: (0, 12*k_index+6, 12*k_index+6),
            3: (6*k_index+3, 6*k_index+3, 0)}[root_type]


def check():
    for root_type, label in ((1, 'Vertex'), (2, 'Edge'), (3, 'Face')):
        root = frozenset(((0, 0), (1, 0), (0, 1))[:root_type])
        seen = frontier = {root}
        for radius in range(RADIUS + 1):
            counts = Counter(map(len, frontier))
            observed = tuple(counts[size] for size in (1, 2, 3))
            assert observed == expected_shell(root_type, radius), (root_type, radius, observed)
            if radius < RADIUS:
                frontier = {node for simplex in frontier for node in neighbors(simplex)} - seen
                seen |= frontier
        print(f'{label} root: vertex, edge and face shell counts agree at every radius 0–{RADIUS}.')


if __name__ == '__main__':
    check()

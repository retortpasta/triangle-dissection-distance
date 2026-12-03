"""Verify the three polygon tilings and the metric data, using exact arithmetic."""

from fractions import Fraction
from itertools import combinations


def point(x, y):
    return Fraction(x), Fraction(y)


O, U, M, R = point(0, 0), point(-2, 2), point(2, 2), point(6, 2)
N, V, W, B = point(7, 1), point(8, 0), point(4, 4), point(14, 2)
SOURCE = (O, V, W)
PARALLELOGRAM = (O, U, R, V)
TARGET = (O, U, B)
PIECES = ((O, U, M), (O, M, R, N), (O, N, V))


def check(condition, message):
    if not condition:
        raise ValueError(message)


def edges(polygon):
    return zip(polygon, polygon[1:] + polygon[:1])


def turn(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def orient_convex(polygon):
    """Return a counterclockwise polygon after checking strict convexity."""
    values = [turn(a, b, v) for a, b in edges(polygon) for v in polygon if v not in (a, b)]
    check(values and len(set(polygon)) == len(polygon), "degenerate polygon")
    if all(value < 0 for value in values):
        return polygon[::-1]
    check(all(value > 0 for value in values), "polygon is not strictly convex")
    return polygon


def area(polygon):
    return abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in edges(polygon))) / Fraction(2)


def clip(polygon, a, b):
    """Intersect a convex polygon with the closed half-plane left of a -> b."""
    result = []
    for p, q in edges(polygon):
        hp, hq = turn(a, b, p), turn(a, b, q)
        if hp >= 0:
            result.append(p)
        if hp * hq < 0:
            t = hp / (hp - hq)
            result.append(tuple(x + t * (y - x) for x, y in zip(p, q)))
    return result


def squared_distance(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b))


def half_turn(polygon, center):
    return tuple(tuple(2 * m - x for m, x in zip(center, p)) for p in polygon)


def verify_tiling(name, board, pieces):
    board = orient_convex(board)
    oriented_pieces = []
    for original, moved in zip(PIECES, pieces, strict=True):
        check(len(original) == len(moved), "vertex count changed")
        for i, j in combinations(range(len(original)), 2):
            check(squared_distance(original[i], original[j]) == squared_distance(moved[i], moved[j]),
                  "corresponding vertex distance changed")
        oriented_pieces.append(orient_convex(moved))
        check(all(turn(a, b, v) >= 0 for a, b in edges(board) for v in moved),
              f"{name}: a piece extends beyond the board")
    for first, second in combinations(oriented_pieces, 2):
        overlap = first
        for a, b in edges(second):
            overlap = clip(overlap, a, b)
        check(area(overlap) == 0, f"{name}: two piece interiors overlap")
    total = sum(map(area, pieces))
    check(total == area(board) == 16, f"{name}: area does not match")
    print(f"{name}: area {total}, all three congruent pieces contained, interiors disjoint")


def verify_metrics():
    lengths = {frozenset((a, b)): squared_distance(a, b) for a, b in combinations(SOURCE, 2)}
    check(lengths == {frozenset((O, V)): 64, frozenset((O, W)): 32, frozenset((V, W)): 32},
          "unexpected source side lengths")
    # Squared distance is strictly convex in either point when the other is fixed.
    # A farthest pair in a triangle therefore consists of two vertices.
    check(squared_distance(U, B) == 256, "target base length differs from 16")
    check(all(squared_distance(a, b) < 256 for a, b in ((O, U), (O, B))),
          "target base is not its unique diameter")
    for a, b, p, expected in ((O, V, W, 4), (U, B, O, 2)):
        check(turn(a, b, p) ** 2 == expected ** 2 * squared_distance(a, b),
              "altitude differs from the stated value")
    print("Unique source diameter OV = 8, target base UB = 16, respective altitudes 4 and 2")


def verify_three_point_bound():
    x = point(6, 1)
    triangle = orient_convex(TARGET)
    check(all(turn(a, b, x) > 0 for a, b in edges(triangle)), "third witness is not interior")
    squared_lengths = tuple(squared_distance(p, q) for p, q in combinations((U, B, x), 2))
    check(squared_lengths == (256, 65, 65), "unexpected witness distances")
    check(min(squared_lengths) > squared_distance(O, V), "witness points fit into two pieces")
    print("Three-point lower bound: UB² = 256, UX² = BX² = 65, each greater than 64")


def main():
    left, middle, right = PIECES
    check(half_turn(left, M) == (W, R, M), "left half-turn vertex correspondence")
    check(half_turn(right, N) == (B, N, R), "right half-turn vertex correspondence")
    verify_tiling("Source triangle", SOURCE, (half_turn(left, M), middle, right))
    verify_tiling("Parallelogram", PARALLELOGRAM, PIECES)
    verify_tiling("Target triangle", TARGET, (left, middle, half_turn(right, N)))
    check(tuple(map(area, PIECES)) == (4, 8, 4), "unexpected individual piece areas")
    verify_metrics()
    verify_three_point_bound()


if __name__ == "__main__":
    main()

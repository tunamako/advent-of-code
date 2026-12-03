from aocd.models import Puzzle
from advent_lib.grid_helpers import Point, Point3D, get_neighbors, parse_text_to_ndarray, print_grid

import cProfile
from collections import defaultdict, namedtuple, Counter, deque
from itertools import permutations, combinations, chain
import re
import math
from pprint import pprint
import numpy as np
import sys
from copy import deepcopy
from functools import cache

YEAR = 2026
DAY = 3


def part_one(_input):
    grid = parse_text_to_ndarray(_input)
    ret = 0
    trees = frozenset({Point(int(x), int(y)) for x, y in np.argwhere(grid=='#')})
    seen_squares = set()
    for p in trees:
        for q in trees:
            if p == q:
                continue
            if abs(p.x - q.x) != abs(p.y - q.y):
                continue
            corners = frozenset({p, q, Point(p.x, q.y), Point(q.x, p.y)})
            if corners in seen_squares:
                continue
            if corners.issubset(trees):
                ret += 1
            seen_squares.add(corners)

    return ret


def get_corners_with_rotations(p, q):
    vec = Point(q.x - p.x, q.y - p.y)

    vec_r = Point(-1 * vec.y, vec.x)
    vec_s = Point(-1 * vec_r.y, vec_r.x)

    r = q + vec_r
    s = r + vec_s

    corners = frozenset({p, q, r, s})
    return corners

def part_two(_input):
    grid = parse_text_to_ndarray(_input)
    ret = 0
    trees = frozenset({Point(int(x), int(y)) for x, y in np.argwhere(grid=='#')})
    seen_squares = set()
    for p in trees:
        for q in trees:
            if p == q:
                continue
            corners = get_corners_with_rotations(p, q)
            if corners in seen_squares:
                continue
            if corners.issubset(trees):
                ret += 1
            seen_squares.add(corners)

    return ret

if __name__ == '__main__':
    puzzle = Puzzle(year=YEAR, day=DAY)
    _input = puzzle.input_data.split('\n')
    #_input = [line[:-1] for line in open('input.txt').readlines()]

    print(part_one(_input))
    print(part_two(_input))

    #cProfile.run('print(part_one(_input))')
    #cProfile.run('print(part_two(_input))')

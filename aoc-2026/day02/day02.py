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
DAY = 2

reverse = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

@cache
def roygbv_dist(a, b):
    a = reverse[a]
    b = reverse[b]
    if b == a:
        return 6
    elif b > a:
        return b - a
    else:
        return (6 - a) + b

def part_one(_input):
    pgm = _input[0]

    ret = 0
    way = 'r'
    for c in pgm:
        ret += roygbv_dist(way, c)
        way = c

    return ret

def part_two(_input):
    pgm = Counter(_input[0])

    ret = 0
    way = 'r'
    while pgm:
        tar = max(pgm, key=lambda c: roygbv_dist(way, c))
        ret += roygbv_dist(way, tar)
        pgm[tar] -= 1
        if pgm[tar] == 0:
            del pgm[tar]
        way = tar

    return ret


if __name__ == '__main__':
    puzzle = Puzzle(year=YEAR, day=DAY)
    _input = puzzle.input_data.split('\n')
    #_input = [line[:-1] for line in open('input').readlines()]

    print(part_one(_input))
    print(part_two(_input))

    #cProfile.run('print(part_one(_input))')
    #cProfile.run('print(part_two(_input))')

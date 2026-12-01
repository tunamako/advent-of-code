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

YEAR = 2026
DAY = 1


def part_one(_input):
    nums = Counter([int(n) for n in _input])
    return math.prod([n[0] for n in nums.most_common(3)])


def part_two(_input):
    nums = Counter([int(n) for n in _input])
    return math.prod([n[0] for n in nums.most_common()[-3:]])


if __name__ == '__main__':
    puzzle = Puzzle(year=YEAR, day=DAY)
    _input = puzzle.input_data.split('\n')
    #_input = [line[:-1] for line in open('input').readlines()]

    print(part_one(_input))
    print(part_two(_input))

    #cProfile.run('print(part_one(_input))')
    #cProfile.run('print(part_two(_input))')

from aocd.models import Puzzle
from advent_lib.grid_helpers import parse_text_to_ndarray, get_neighbors, CARDINAL_DIRECTIONS

import cProfile
from collections import defaultdict, namedtuple, Counter, deque
from itertools import permutations, combinations, chain
import re
import math
from pprint import pprint
import numpy as np
import sys
from copy import deepcopy
import os
from shapely.geometry import LineString, Polygon, Point
import matplotlib.pyplot as plt

YEAR = 2025
DAY = 9

def rect_area(p, q):
    return (abs(p.x - q.x) + 1) * (abs(p.y - q.y) + 1)

def part_one(_input):
    red_tiles = [Point(*map(int, line.split(','))) for line in _input]
    return max(rect_area(p, q) for p, q in combinations(red_tiles, 2))

def part_two(_input):
    red_tiles = [Point(*map(int, line.split(','))) for line in _input]
    green_tiles = Polygon(red_tiles)

    ret = 0
    for p, q in combinations(red_tiles, 2):
        rect = Polygon([p, Point(p.x, q.y), q, Point(q.x, p.y)])
        if green_tiles.contains(rect):
            ret = max(ret, rect.area)

    return int(ret)


if __name__ == '__main__':
    puzzle = Puzzle(year=YEAR, day=DAY)
    _input = puzzle.input_data.split('\n')
    dir_path = os.path.dirname(os.path.realpath(__file__))
    #_input = [line[:-1] for line in open(os.path.join(dir_path, 'input')).readlines()]

    #print(part_one(_input))
    #print(part_two(_input))

    cProfile.run('print(part_one(_input))')
    cProfile.run('print(part_two(_input))')

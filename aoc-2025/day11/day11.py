from aocd.models import Puzzle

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
import networkx as nx

YEAR = 2025
DAY = 11

def build_graph(_input):
    graph = nx.DiGraph()

    for line in _input:
        lhs, rhs = line.split(": ")
        rhs = rhs.split(' ')

        for r in rhs:
            graph.add_edge(lhs, r)
    return graph

def part_one(_input):
    graph = build_graph(_input)
    return len(list(nx.all_simple_paths(graph, "you", "out")))





def part_two(_input):
    graph = build_graph(_input)
    node_path_count = dict()
    # find number of paths from svr to fft
    for edge in nx.dfs_edges(graph, "svr"):
        print(edge)
    return
    # find number of paths from fft to dac
    # find number of paths from dac to out
    # multiply them together

    path = nx.shortest_path(graph, "svr", "out")
    print(path)
    return
    paths = list(nx.all_simple_paths(graph, "svr", "out"))

    print(len(paths))
    acc = 0
    for p in paths:
        if "fft" in p and "dac" in p:
            acc += 1
    return acc

if __name__ == '__main__':
    puzzle = Puzzle(year=YEAR, day=DAY)
    _input = puzzle.input_data.split('\n')
    dir_path = os.path.dirname(os.path.realpath(__file__))
    #_input = [line[:-1] for line in open(os.path.join(dir_path, 'input')).readlines()]

    #print(part_one(_input))
    print(part_two(_input))

    #cProfile.run('print(part_one(_input))')
    #cProfile.run('print(part_two(_input))')

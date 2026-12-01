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
import matplotlib.pyplot as plt
from scipy.optimize import linprog, LinearConstraint, milp, Bounds

YEAR = 2025
DAY = 10


class Machine:

    def __init__(self, input_string):
        tmp = input_string.split(' ')
        self.ideal = [int(state == '#') for state in tmp[0][1:-1]]
        self.ideal = sum(j<<i for i,j in enumerate(reversed(self.ideal)))
        self.jolt_req = set(eval(tmp[-1]))

        self.buttons = []
        for b in tmp[1:-1]:
            base = [0 for  i in range(len(tmp[0]) - 2)]

            if len(b) == 3:
                b = b.strip('()')
                button = tuple([int(b)])
            else:
                button = eval(b)
            
            for i in button:
                base[i] = 1
            base = sum(j<<i for i,j in enumerate(reversed(base)))

            self.buttons.append(base)

        self.states = nx.DiGraph()
        self.generate_graph()
        #nx.draw(self.states, with_labels=True)
        #plt.show()

    def generate_graph(self):
        seen = set()
        stack = [0]
        while stack:
            state = stack.pop()
            for b in self.buttons:
                next_state = state ^ b
                self.states.add_edge(state, next_state)
                
                if next_state not in seen:
                    stack.append(next_state)

            seen.add(state)

    def shortest_ideal_path(self):
        return nx.shortest_path(self.states, source=0, target=self.ideal)

def part_one(_input):
    machines = [Machine(line) for line in _input]
    ret = 0
    for m in machines:
        ret += len(m.shortest_ideal_path()) - 1
    return ret

def part_two(_input):
    ret = 0
    for line in _input:
        tmp = line.split(' ')
        jolt_req = tmp[-1]
        jolt_req = list(map(int, jolt_req.strip('{}').split(',')))

        buttons = []
        for b in tmp[1:-1]:
            if len(b) == 3:
                b = b.strip('()')
                button = tuple([int(b)])
            else:
                button = eval(b)
            buttons.append(button)

        A = np.zeros((len(jolt_req), len(buttons)))
        b = np.array(jolt_req)
        c = np.ones(len(buttons))

        for b_num, button in enumerate(buttons):
            for jolt_num in button:
                A[jolt_num][b_num] = 1

        constraint = LinearConstraint(A, b, b)
        res = milp(c=c, constraints=constraint, integrality=1)
        ret += res.fun

    return ret

if __name__ == '__main__':
    puzzle = Puzzle(year=YEAR, day=DAY)
    _input = puzzle.input_data.split('\n')
    dir_path = os.path.dirname(os.path.realpath(__file__))
    #_input = [line[:-1] for line in open(os.path.join(dir_path, 'input')).readlines()]

    #print(part_one(_input))
    #print(part_two(_input))

    cProfile.run('print(part_one(_input))')
    cProfile.run('print(part_two(_input))')

#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from base import Node, Problem, Map, RouteProblem, path_states, path_actions, reportStatistics, CountCalls
from pancake import PancakeProblem
from algorithms.uninformed.BFS_tree import BFS_tree
from algorithms.uninformed.BFS_graph import BFS_graph
from algorithms.uninformed.DFS_tree import DFS_tree
from algorithms.uninformed.DFS_graph import DFS_graph
from algorithms.uninformed.DLS import depth_limited_search
from algorithms.uninformed.IDS import iterative_deepening_search
from algorithms.uninformed.UCS import uniformed_cost_search
from algorithms.informed.Greedy import greedy
from algorithms.informed.Astar_tree import astar_tree
from algorithms.informed.Astar_graph import astar_graph

######################

# Q1: Lisez deque, heapq, qui seront utilisés pour mettre en ouvre les stratégies

#Q2  expliquez __repr__, __len__, __lt__, __eq__

# __repr__ : utilise pour representer un noued, permettre aussi l'appelle a la fonction print
# __len__  : utilise pour definir la longuer d'un noued
# __lt__   : utilise pour definir comment on peut dire q'un noued est petit qu'un autre noeud
# __eq__   : utilise pour deinir comment on peut dire que deux noued sont egaux

#Q3 expliquez **kwds
# **kwds permet de passer un nombre variable d'arguments nommés à une fonction
# ils sont stockés dans un dictionnaire

# Q3 expliquez yield (générateurs)
# yield permet de créer un générateur: la fonction retourne les valeurs une par une
# sans tout calculer d'avance, ce qui économise la mémoire

"""------------- queue = deque() ------------------------

ajouter un element
append : ajouter un element a la fin de la pile  : queue.append(element)
appendleft : ajouter un element au sommet de la pile  : queue.appendleft(element)

enlever un element :
pop : pour retirer un element de la fin de la file : queue.pop()
popleft : pour retirer un element du sommet de la file : queue.popleft()
"""

"""------------------------- list ------------------------
l = list()
ajouter un element a la fin de la list : l.append(element)
retirer un element de la fin de la list : l.pop()
"""


def show_problem(problem):
    if isinstance(problem, RouteProblem):
        print("\nGraph:")
        for state, neighbors in problem.map.neighbors.items():
            links = "  |  ".join("{} (cost: {})".format(n, problem.map.distances[state, n]) for n in neighbors)
            print("  {:<5} -->  {}".format(state, links))
    elif isinstance(problem, PancakeProblem):
        print("\nInitial state: {}".format(problem.initial))
        print("Goal state:    {}".format(problem.goal))
    print()

def compare(label, problem, algorithms):
    print("\n========== {} ==========".format(label))
    show_problem(problem)
    print("{:<30} {:<50} {:>6} {:>7}".format("Algorithm", "Path", "Cost", "Nodes"))
    print("-" * 97)
    for algo in algorithms:
        prob = CountCalls(problem)
        soln = algo(prob)
        full_path = path_states(soln)
        if len(full_path) > 5:
            path = "{} -> ... -> {}".format(full_path[0], full_path[-1])
        else:
            path = " -> ".join(str(s) for s in full_path)
        cost = int(soln.path_cost)
        nodes = prob._counts['result']
        print("{:<30} {:<50} {:>6} {:>7}".format(algo.__name__, path, cost, nodes))


def show_map_examples():
    exemple1 = Map([('s','a'),('s','b'), ('s','d'),('a','c'), ('b','d'),('c','d'),('c','g'),
           ('d','g')], directed=True)
    print("\nUnweighted Directed Map")
    print("------------------------------------------------")
    print("affichage distances :\n", exemple1.distances)
    print("affichage voisins :\n", exemple1.neighbors)

    exemple2 = Map([('s','a'),('s','b'), ('s','d'),('a','c'),('c','b'),('b','a'),('d','b'),('c','g')],
                   directed=False)
    print("\nUnweighted Undirected Map")
    print("------------------------------------------------")
    print("affichage distances :\n", exemple2.distances)
    print("affichage voisins :\n", exemple2.neighbors)

    exemple3 = Map({('s','a'):1,('s','b'):2, ('s','d'):3,('a','c'):4,('c','b'):5,('b','a'):6,
                    ('d','b'):7,('c','g'):8}, directed=True)
    print("\nWeighted Directed Map")
    print("------------------------------------------------")
    print("affichage distances :\n", exemple3.distances)
    print("affichage voisins :\n", exemple3.neighbors)

    exempleCours = Map({('s','d'):3, ('s','e'):9, ('s','p'):1, ('d','b'):1,
    ('d','c'):8, ('d','e'):2,('b','a'):2, ('c', 'a'):2, ('h', 'p'):2, ('h', 'q'):1,
    ('e', 'h'):8, ('e', 'r'):2, ('r', 'f'):1, ('f', 'c'):5 , ('f', 'g'):2},
                       directed=True)
    print("\nexempleCours")
    print("------------------------------------------------")
    print("affichage distances :\n", exempleCours.distances)
    print("affichage voisins :\n", exempleCours.neighbors)


def main():
    exempleExamen = Map({('S','A'):1, ('S','C'):1, ('A','B'):1, ('A','F'):1,
     ('C','E'):1, ('E','F'):1,('F','D'):1, ('D', 'G'):1, ('E', 'G'):1}, directed=True)
    p1 = RouteProblem('S','G', map=exempleExamen)

    romania = Map(
    {('O', 'Z'):  71, ('O', 'S'): 151, ('A', 'Z'): 75, ('A', 'S'): 140, ('A', 'T'): 118,
     ('L', 'T'): 111, ('L', 'M'):  70, ('D', 'M'): 75, ('C', 'D'): 120, ('C', 'R'): 146,
     ('C', 'P'): 138, ('R', 'S'):  80, ('F', 'S'): 99, ('B', 'F'): 211, ('B', 'P'): 101,
     ('B', 'G'):  90, ('B', 'U'):  85, ('H', 'U'): 98, ('E', 'H'):  86, ('U', 'V'): 142,
     ('I', 'V'):  92, ('I', 'N'):  87, ('P', 'R'): 97},
    {'A': ( 76, 497), 'B': (400, 327), 'C': (246, 285), 'D': (160, 296), 'E': (558, 294),
     'F': (285, 460), 'G': (368, 257), 'H': (548, 355), 'I': (488, 535), 'L': (162, 379),
     'M': (160, 343), 'N': (407, 561), 'O': (117, 580), 'P': (311, 372), 'R': (227, 412),
     'S': (187, 463), 'T': ( 83, 414), 'U': (471, 363), 'V': (535, 473), 'Z': (92, 539)})
    r1 = RouteProblem('A', 'B', map=romania)
    r2 = RouteProblem('P', 'T', map=romania)
    r3 = RouteProblem('N', 'L', map=romania)

    c1 = PancakeProblem((4, 6, 2, 5, 1, 3))
    c2 = PancakeProblem((1, 3, 7, 5, 2, 6, 4))
    c3 = PancakeProblem((1, 7, 2, 6, 3, 5, 4))
    c4 = PancakeProblem((1, 3, 5, 7, 9, 2, 4, 6, 8))

    algos_uninformed = [BFS_tree, BFS_graph, DFS_tree, DFS_graph, depth_limited_search, iterative_deepening_search]
    algos_all = algos_uninformed + [uniformed_cost_search, greedy, astar_tree, astar_graph]
    algos_pancake = [BFS_graph, DFS_graph, uniformed_cost_search, greedy, astar_tree, astar_graph]

    menu = {
        '1': ("Map examples",             lambda: show_map_examples()),
        '2': ("p1: S->G (exempleExamen)", lambda: compare("p1: S->G (exempleExamen)", p1, algos_all)),
        '3': ("r1: A->B (Romania)",       lambda: compare("r1: A->B", r1, algos_all)),
        '4': ("r2: P->T (Romania)",       lambda: compare("r2: P->T", r2, algos_all)),
        '5': ("r3: N->L (Romania)",       lambda: compare("r3: N->L", r3, algos_all)),
        '6': ("Pancake c1",               lambda: compare("c1: (4,6,2,5,1,3)", c1, algos_pancake)),
        '7': ("Pancake c2",               lambda: compare("c2: (1,3,7,5,2,6,4)", c2, algos_pancake)),
        '8': ("Pancake c3",               lambda: compare("c3: (1,7,2,6,3,5,4)", c3, algos_pancake)),
        '9': ("Pancake c4",               lambda: compare("c4: (1,3,5,7,9,2,4,6,8)", c4, algos_pancake)),
        'a': ("All Romania",              lambda: [show_map_examples(),
                                                   compare("p1: S->G (exempleExamen)", p1, algos_all),
                                                   compare("r1: A->B", r1, algos_all),
                                                   compare("r2: P->T", r2, algos_all),
                                                   compare("r3: N->L", r3, algos_all)]),
        'b': ("All Pancake",              lambda: [compare("c1: (4,6,2,5,1,3)", c1, algos_pancake),
                                                   compare("c2: (1,3,7,5,2,6,4)", c2, algos_pancake),
                                                   compare("c3: (1,7,2,6,3,5,4)", c3, algos_pancake),
                                                   compare("c4: (1,3,5,7,9,2,4,6,8)", c4, algos_pancake)]),
    }

    while True:
        print("\n======= Menu =======")
        for key, (label, _) in menu.items():
            print("{}. {}".format(key, label))
        print("0. Exit")
        print("====================")
        choice = input("Choice: ").strip()
        if choice == '0':
            break
        elif choice in menu:
            menu[choice][1]()
        else:
            print("Invalid choice.")


if __name__ == '__main__':
    main()

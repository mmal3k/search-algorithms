from base import Node, is_cycle, expand, Failure
from queue import PriorityQueue

def f(problem , node) : 
    return problem.h(node) + node.path_cost 
def astar_tree(problem) :

    node = Node(problem.initial)

    frontier = PriorityQueue()
    frontier.put((f(problem , node) , node))

    while not frontier.empty() : 
        priority , node = frontier.get()

        if problem.is_goal(node.state) : 
            return node
        
        for child in expand(problem ,node) : 
            if is_cycle(child) : continue 
            frontier.put((f(problem , child) , child))

    return Failure  
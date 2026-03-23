from base import Node, expand, Failure
from queue import PriorityQueue

def f(problem , node) : 
    return problem.h(node) + node.path_cost 

def astar_graph(problem) :

    node = Node(problem.initial)

    frontier = PriorityQueue()
    frontier.put((f(problem , node) , node))

    seen = set()

    while not frontier.empty() : 
        priority , node = frontier.get()

        if problem.is_goal(node.state) : 
            return node

        seen.add(node.state)
        
        for child in expand(problem ,node) : 
            if child.state in seen : continue 
            
            frontier.put((f(problem , child) , child))


    return Failure  
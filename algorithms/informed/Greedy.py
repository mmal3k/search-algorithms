from base import Node, expand, Failure
from queue import PriorityQueue

def greedy(problem) :
    node = Node(problem.initial)

    frontier = PriorityQueue()
    frontier.put((problem.h(node) , node))

    seen = set()

    while not frontier.empty() : 
        priority , node = frontier.get()

        if problem.is_goal(node.state) : 
            return node

        seen.add(node.state)

        for child in expand(problem ,node) : 
            if child.state in seen : continue 
            frontier.put((problem.h(child) , child))

    return Failure  
    
    
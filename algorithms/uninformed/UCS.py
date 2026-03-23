from base import Node , Failure , expand
from queue import PriorityQueue


def uniformed_cost_search(problem) : 
    node = Node(problem.initial)

    frontier = PriorityQueue()
    frontier.put((node.path_cost, node))    

    seen = set()
    
    while not frontier.empty() : 
        priority , node = frontier.get()    

        if problem.is_goal(node.state) : 
            return node 

        seen.add(node.state)

        
        for child in expand(problem , node) : 
            if child.state in seen : 
                continue
            frontier.put((child.path_cost , child))
        
    return Failure 
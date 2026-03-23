from base import Node, LIFOQueue, expand, Failure, cutoff, is_cycle


def depth_limited_search(problem, limit=10):
    "Search deepest nodes in the search tree first."
    node = Node(problem.initial)
    frontier = LIFOQueue([node])
    result = Failure 
    while frontier : 
        node = frontier.pop()

        if problem.is_goal(node.state) : 
            return node 
        
        if len(node) > limit : 
            result = cutoff
            continue 

        for child in reversed(list(expand(problem , node))) :
            if is_cycle(child) : continue
            frontier.append(child)

    return result 


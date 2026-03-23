from base import Node, LIFOQueue, expand, Failure, is_cycle


def DFS_tree(problem):

    "Profondeur d'abord il peut y avoir de répétitions des noeuds "

    node = Node(problem.initial)    
    frontier = LIFOQueue([node])

    while frontier : 
        node = frontier.pop() 
        
        if problem.is_goal(node.state) : return node 
        
        for child in reversed(list(expand(problem , node))): 
            if is_cycle(child) : continue
            frontier.append(child)
    
            
    return Failure            
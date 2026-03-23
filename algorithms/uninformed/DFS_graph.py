from base import Node, LIFOQueue, expand, Failure


def DFS_graph(problem):
    
    "Profondeur d'abord il peut y avoir de répétitions des noeuds "
    node = Node(problem.initial)    
    seen = set()
    frontier = LIFOQueue([node])

    while frontier : 
        node = frontier.pop() 

        if node.state in seen : continue 
        seen.add(node.state)

        if problem.is_goal(node.state) :
            return node  
        
        for child in reversed(list(expand(problem , node))): 
            if child.state in seen : 
                continue 
            frontier.append(child)
            
    return Failure            

from base import Node, FIFOQueue, expand, Failure


def BFS_graph(problem):
    
    """Largeur d'abord il n'y  a pas de répétitions des noeuds 
    """
   
    node = Node(problem.initial)
    if problem.is_goal(problem.initial):
        return node
    frontier = FIFOQueue([node])
    reached = set()
    
    while frontier:
        #print("frontier :{} ".format(frontier))
        node = frontier.pop()
        #print("node :{}".format(node))
        children =expand(problem,node)
        for node_child in children:
        #for child in expand(problem,node):
            etat = node_child.state
            if problem.is_goal(etat):
                return node_child
        
            else:
                if etat not in reached :
                    reached.add(etat)
                    frontier.appendleft(node_child)   
    return Failure  

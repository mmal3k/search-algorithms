from base import Node, FIFOQueue, expand, Failure


def BFS_tree(problem):
    
    """largeur d'abord il peut y avoir de répétitions des noeuds.
    """
    

    node = Node(problem.initial)
    if problem.is_goal(problem.initial):
        return node
    frontier = FIFOQueue([node])
    while frontier:
        #print("frontier :{} ".format(frontier))
        node = frontier.pop()
        #print("node :{}".format(node))
        children =expand(problem,node)
        for node_child in children:
        #for node_child in expand(problem,node):
            etat = node_child.state
            if problem.is_goal(etat):
                return node_child
            frontier.appendleft(node_child)
    return Failure
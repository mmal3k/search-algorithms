#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

Created on Wed Jan  5 11:02:00 2022

@author: nihal
"""

from collections import defaultdict, deque, Counter
import math,sys
import heapq
######################

# Q1: Lisez deque,  heapq, qui seront utilisés pour mettre en ouvre les stratégies


class Node:
    "A Node in a search tree."
    def __init__(self, state, parent=None, action=None, path_cost=0):
        #self.__dict__.update(state=state, parent=parent, action=action, path_cost=path_cost)
        self.state=state;
        self.parent=parent;
        self.action=action;
        self.path_cost=path_cost;

    def __repr__(self): 
        return '{}'.format(self.state)
    def __len__(self): 
        return 0 if self.parent is None else (1 + len(self.parent))
    def __lt__(self, other): 
        return self.path_cost < other.path_cost
    def __eq__(self, other):
        return isinstance(other, Node) and self.state == other.state

#Q2  expliquez __repr__, __len__, __lt__, __eq__

# __repr__ : utilise pour representer un noued, permettre aussi l'appelle a la fonction print
# __len__  : utilise pour definir la longuer d'un noued
# __lt__   : utilise pour definir comment on peut dire q'un noued est petit qu'un autre noeud
# __eq__   : utilise pour deinir comment on peut dire que deux noued sont egaux 

################ Les noeuds spécieux
# Indicates an algorithm couldn't find a solution (chemin coût infini)
Failure = Node('failure', path_cost=math.inf) 
# Indicates iterative deepening search was cut off.
cutoff  = Node('cutoff',  path_cost=math.inf) 



######################
class Problem(object):
    """The abstract class for a formal problem. A new domain subclasses this,
    overriding `actions` and `results`, and perhaps other methods.
    The default heuristic is 0 and the default action cost is 1 for all states.
    When you create an instance of a subclass, specify `initial`, and `goal` states 
    (or give an `is_goal` method) and perhaps other keyword args for the subclass."""

    def __init__(self, initial=None, goal=None, **kwds): 
        self.__dict__.update(initial=initial, goal=goal, **kwds) 
        
    #Q3expliquez **kwds     

    def actions(self, state):        raise NotImplementedError
    def result(self, state, action): raise NotImplementedError
    def is_goal(self, state):        return state == self.goal
    def action_cost(self, s, a, s1): return 1
    
    def h(self, node):               return 0 #sera utilisé pour recherche informée
    
   # def __str__(self):
     #   return '{}({!r}, {!r})'.format(
      #      type(self).__name__, self.initial, self.goal)
    
   
    
##########################################

######méthode pour développer un noeud
def expand(problem, node):
    "Expand a node, generating the children nodes."
    s = node.state
    for action in problem.actions(s):
        s1 = problem.result(s, action)
        cost = node.path_cost + problem.action_cost(s, action, s1)
        yield Node(s1, node, action, cost)

# Q3 expliquez  yield (générateurs)




#######méthode pour trouver les actions du chemin pour la solution

def path_actions(node):
    "The sequence of actions to get to this node."
    if node.parent is None:
        return []  
    return path_actions(node.parent) + [node.action]




######méthode pour trouver le chemin pour la solution
def path_states(node):
    "The sequence of states to get to this node."
    if node in (cutoff, Failure, None): 
        return []
    return path_states(node.parent) + [node.state]



######### QUEUES #########

FIFOQueue = deque

LIFOQueue = list

#Expliquer  comment on peut réaliser les opérations 
#pour ajouter et pour enléver un élément dans ces structures de données.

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

###### On va définir une sous classe de Problem  RouteProblem
#####On passera  dictionnaires (**kwds) pour les liens entre ville)
#####et pour les locations



class RouteProblem(Problem):
    """A problem to find a route between locations on a `Map`.
    Create a problem with RouteProblem(start, goal, map=Map(...)}).
    States are the vertexes in the Map graph; actions are destination states."""
    
    def actions(self, state): 
        """ Overriding 
        The places neighboring `state`."""
        return self.map.neighbors[state]
    
    def result(self, state, action):
        """
        Overriding
        Go to the `action` place, if the map says that is possible."""
        return action if action in self.map.neighbors[state] else state
    
    def action_cost(self, s, action, s1):
        """Overriding
        The distance (cost) to go from s to s1."""
        return self.map.distances[s, s1]
    
    



"""  Il faut comprendre la classe Map. Il y a des questions  dans main.
 Repondre  aux questions sur la classe Map pour mieux comprendre
 

Après avoir fait les exercises pour les objets Map modifier la méthode multimap
pour que les neighbors soient ordonnées en ordre alphabétique

"""

######Classe Map

class Map:
    """A map of places in a 2D world: a graph with vertexes and links between them. 
    In `Map(links, locations)`, `links` can be either [(v1, v2)...] pairs, 
    or a {(v1, v2): distance...} dict. Optional `locations` can be {v1: (x, y)} 
    If `directed=False` then for every (v1, v2) link, we add a (v2, v1) link."""

    def __init__(self, links, locations=None, directed=False):
        
        #if not hasattr(links, 'items'): 
           # links = {link: 1 for link in links}
        # Distances are 1 by default, if the input is not dict but the list of arcs
        
        
        # Distances are 1 by default, if the input is not dict but the list of arcs
        if not type(links) is dict: 
            links = {link: 1 for link in links}
         
        
        
        if not directed:
            for (v1, v2) in list(links):
                links[v2, v1] = links[v1, v2]
        #Arc in opposite size is included if it is not directed.
                
        self.distances = links
        # distances is now a dict as {(v1, v2): distance...} 
        
    
        
        #neighbors is a dict of {s: [list of successors of s]}
        self.neighbors=defaultdict(list)
        for s,s1 in links.keys():
            self.neighbors[s].append(s1)
        
        if locations:
            self.locations=locations
        else:
            self.locations = defaultdict(lambda: (0, 0))
           

    



########################

    
def is_cycle(node, k=30):
    "Does this node form a cycle of length k or less?"
    def find_cycle(ancestor, k):
        return (ancestor is not None and k > 0 and
                (ancestor.state == node.state or find_cycle(ancestor.parent, k - 1)))
    return find_cycle(node.parent, k)


##########

def BFS_tree(problem):
    
    """largeur d'abord il peut y avoir de répétitions des noeuds.
    """
    

    node = node(problem.initial)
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

#############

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


################################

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
        
#############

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
    
##################

######################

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

####################

def iterative_deepening_search(problem):
    "Do depth-limited search with increasing depth limits."
    for limit in range(sys.maxsize) : 
        result = depth_limited_search(problem , limit)  
        if result != cutoff : 
            return result 
    return Failure 
        
#We'll use CountCalls to wrap a Problem object in such a way that calls
# to its methods are delegated to the original problem, but each call increments a counter.
# Once we've solved the problem, we print out summary statistics.
class CountCalls:
    """Delegate all attribute gets to the object, and count them in ._counts"""
    def __init__(self, obj):
        self._object = obj
        self._counts = Counter()
        
    def __getattr__(self, attr):
        "Delegate to the original object, after incrementing a counter."
        self._counts[attr] += 1
        return getattr(self._object, attr)

def reportStatistics( methode, probleme):
     print(methode.__name__ + ':')
     prob = CountCalls(probleme)
     soln = methode(prob)
     counts = prob._counts
     counts.update(cost=soln.path_cost) 
     print('{:9} nodes |{:9} goal |{:5} cost '.format(
           counts['result'], counts['is_goal'], counts['cost']))
     
def main():
    
#####################
    
#Question1: exemples simples pour comprendre la classe  Map"
 
    # exemple1 = Map([('s','a'),('s','b'), ('s','d'),('a','c'), ('b','d'),('c','d'),('c','g'),
    #        ('d','g')], directed=True) 
    # print("Unweighted Directed Map")
    # print("------------------------------------------------")
    # print("affichage distances : \n",exemple1.distances)
    # print("------------------------------------------------")
    # print("affichage voisins : \n", exemple1.neighbors)
    # print("------------------------------------------------")
    
    # exemple2 = Map([('s','a'),('s','b'), ('s','d'),('a','c'),('c','b'),('b','a'),('d','b'),('c','g')], 
    #                directed=False)
    # print("Unweighted Undirected Map")
    # print("------------------------------------------------")
    # print("affichage distances : \n",exemple2.distances)
    # print("------------------------------------------------")
    # print("affichage voisins : \n", exemple2.neighbors)
    # print("------------------------------------------------")
  
    # exemple3 = Map({('s','a'):1,('s','b'):2, ('s','d'):3,('a','c'):4,('c','b'):5,('b','a'):6,
    #                 ('d','b'):7,('c','g'):8}, directed=True)
    # print("Weighted Directed Map")
    # print("------------------------------------------------")
    # print("affichage distances \n",exemple3.distances)
    # print("------------------------------------------------")
    # print("affichage voisins \n", exemple3.neighbors)
    # print("------------------------------------------------")
    
    # exempleCours = Map({('s','d'):3, ('s','e'):9, ('s','p'):1, ('d','b'):1,
    # ('d','c'):8, ('d','e'):2,('b','a'):2, ('c', 'a'):2, ('h', 'p'):2, ('h', 'q'):1,
    # ('e', 'h'):8, ('e', 'r'):2, ('r', 'f'):1, ('f', 'c'):5 , ('f', 'g'):2}, 
    #                    directed=True);
    #print("affichage distances \n",exempleCours.distances)
    #print("affichage voisins \n", exempleCours.neighbors)
    
#Question2    
    exempleExamen = Map({('S','A'):1, ('S','C'):1, ('A','B'):1, ('A','F'):1,
     ('C','E'):1, ('E','F'):1,('F','D'):1, ('D', 'G'):1, ('E', 'G'):1}, directed=True);
    
    p1 =RouteProblem('S','G', map = exempleExamen)
     
   
    #p1 =RouteProblem('s','g', map = exempleCours)
    
    print("BFS_tree")
    print(path_states(BFS_tree(p1)))
    reportStatistics(BFS_tree,p1)
    
    print("BFS_graph")
    print(path_states(BFS_graph(p1)))
    reportStatistics(BFS_graph,p1)
#Question3

    #print("DFS_tree")
    #print(path_states(DFS_tree(p1)))
    ##print(path_actions(DFS_tree(p1)))
    #reportStatistics(DFS_tree,p1)
    #print("DFS_graph")
    #print(path_states(DFS_graph(p1)))
    #print(path_actions(DFS_graph(p1)))
    #reportStatistics(DFS_graph,p1)

 
    #print("DFS_rec_graph")
    #print(path_states(DFS_rec_graph(p1)))
    #reportStatistics(DFS_rec_graph,p1)
 
    
###### La carte de la Roumanie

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
    #r4 = RouteProblem('O', 'M', map=romania)


    # print("BFS_tree")
    # print(path_states(BFS_tree(r1)))
    # reportStatistics(BFS_tree,r1)

    # print("BFS_graph")
    # print(path_states(BFS_graph(r1)))
    # reportStatistics(BFS_graph,r1)


   # print("DFS_tree")
   # print(path_states(DFS_tree(r1)))
   # reportStatistics(DFS_tree,r1)
"""
    print("DFS_graph")
    print(path_states(DFS_graph(r1)))
    reportStatistics(DFS_graph,r1)

    print("DFS_rec_graph")
    print(path_states(DFS_rec_graph(r1)))
    reportStatistics(DFS_rec_graph,r1)
    
    print("DFS_limited")
    print(path_states(depth_limited_search(r1)))
    reportStatistics(depth_limited_search,r1)
    
    print("iterative_deeping")
    print(path_states(iterative_deepening_search(r1)))
    reportStatistics(iterative_deepening_search,r1)
    
    print("BFS_tree")
    print(path_states(BFS_tree(r3)))
    reportStatistics(BFS_tree,r3)
    
    print("BFS_graph")
    print(path_states(BFS_graph(r3)))
    reportStatistics(BFS_graph,r3)

    print("DFS_tree")
    print(path_states(DFS_tree(r3)))
    reportStatistics(DFS_tree,r3)
    
    print("DFS_graph")
    print(path_states(DFS_graph(r3)))
    reportStatistics(DFS_graph,r3)
    
    print("DFS_limited")
    print(path_states(depth_limited_search(r3)))
    reportStatistics(depth_limited_search,r3)
    
    print("iterative_deeping")
    print(path_states(iterative_deepening_search(r3)))
    reportStatistics(iterative_deepening_search,r3)
    
    print("BFS_graph")
    print(path_states(BFS_graph(r5)))
    
    print("DFS_graph")
    print(path_states(DFS_rec_graph(r1)))
    
    print("DFS_limited")
    print(path_states(depth_limited_search(r1)))
    
    
    print("iterative_deeping")
    print(path_states(iterative_deepening_search(r5)))

    """
#Question0:  Complétez les fonctions avec pass"

""" On a créé un graphe orienté à partir de la liste des arcs
Dessinez le graphe exemple1"""
 
 
"""Question 1: Dessinez les arborecences de recherche et 
 comparez les noeuds explorés et les résultats trouvés
 par BFS_tree, BFS_graph, DFS_rec_tree, DFS_rec_graph"""
     
# print("1resultat: {} ; chemin :{}".format( BFS_tree(p1), path_states(BFS_tree(p1))))
 
 
 #print("2resultat: {} ; chemin :{}".format( BFS_graph(p1), path_states(BFS_graph(p1))))
 
""" Dessinez les arborecences de recherche pour les deux versions
 Comparez les nouds explorés et les résultats trouvés
 """
 
 #print("3resultat: {} ; chemin :{}".format( DFS_rec_tree(p1), path_states(DFS_rec_tree(p1))))
 
 
 #print("r4resultat: {} ; chemin :{}".format( DFS_rec_graph(p1), path_states(DFS_rec_graph(p1))))
 
 
 
 
"""Question 2: Quels résultats vous allez trouver pour
p1 =RouteProblem('s','x', map = exemple1)"""
 
"""Question 3  Dessinez les arborecences de recherche et 
 comparez les noeuds explorés et les résultats trouvés
 par BFS_tree, BFS_graph, DFS_rec_tree, DFS_rec_graph"""
 
  

 
 
#p2 =RouteProblem('s','g', map = exemple2)
 
 #print("5resultat: {} ; chemin :{}".format( BFS_tree(p2), path_states(BFS_tree(p2))))
 
 
# print("6resultat: {} ; chemin :{}".format( BFS_graph(p2), path_states(BFS_graph(p2))))
 
 
 
#print("7resultat: {} ; chemin :{}".format( DFS_rec_tree(p2), path_states(DFS_rec_tree(p2))))
 
 
#print("8resultat: {} ; chemin :{}".format( DFS_rec_graph(p2), path_states(DFS_rec_graph(p2))))
 

#Vous allez considérer maintenant pour DFS_tree la version qui était en commentaire
    


if __name__ == '__main__':
     main()

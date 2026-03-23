from collections import defaultdict, deque, Counter
import math, sys
import heapq

class Node:
    "A Node in a search tree."
    def __init__(self, state, parent=None, action=None, path_cost=0):
        self.state = state
        self.parent = parent
        self.action = action
        self.path_cost = path_cost

    def __repr__(self):
        return '{}'.format(self.state)
    def __len__(self):
        return 0 if self.parent is None else (1 + len(self.parent))
    def __lt__(self, other):
        return self.path_cost < other.path_cost
    def __eq__(self, other):
        return isinstance(other, Node) and self.state == other.state

Failure = Node('failure', path_cost=math.inf)
cutoff  = Node('cutoff',  path_cost=math.inf)

class Problem(object):
    def __init__(self, initial=None, goal=None, **kwds):
        self.__dict__.update(initial=initial, goal=goal, **kwds)
    def actions(self, state):        raise NotImplementedError
    def result(self, state, action): raise NotImplementedError
    def is_goal(self, state):        return state == self.goal
    def action_cost(self, s, a, s1): return 1
    def h(self, node):               return 0


def expand(problem, node):
    "Expand a node, generating the children nodes."
    s = node.state
    for action in problem.actions(s):
        s1 = problem.result(s, action)
        cost = node.path_cost + problem.action_cost(s, action, s1)
        yield Node(s1, node, action, cost)


def path_actions(node):
    "The sequence of actions to get to this node."
    actions = []
    while node.parent is not None:
        actions.append(node.action)
        node = node.parent
    return actions[::-1]


def path_states(node):
    "The sequence of states to get to this node."
    if node in (cutoff, Failure, None):
        return []
    states = []
    while node is not None:
        states.append(node.state)
        node = node.parent
    return states[::-1]


FIFOQueue       = deque
LIFOQueue       = list

def is_cycle(node, k=30):
    "Does this node form a cycle of length k or less?"
    def find_cycle(ancestor, k):
        return (ancestor is not None and k > 0 and
                (ancestor.state == node.state or find_cycle(ancestor.parent, k - 1)))
    return find_cycle(node.parent, k)

class Map:
    """A map of places in a 2D world: a graph with vertexes and links between them."""
    def __init__(self, links, locations=None, directed=False):
        if not type(links) is dict:
            links = {link: 1 for link in links}
        if not directed:
            for (v1, v2) in list(links):
                links[v2, v1] = links[v1, v2]
        self.distances = links
        self.neighbors = defaultdict(list)
        for s, s1 in links.keys():
            self.neighbors[s].append(s1)
        if locations:
            self.locations = locations
        else:
            self.locations = defaultdict(lambda: (0, 0))


class RouteProblem(Problem):
    """A problem to find a route between locations on a Map."""
    def actions(self, state):
        return self.map.neighbors[state]
    def result(self, state, action):
        return action if action in self.map.neighbors[state] else state
    def action_cost(self, s, action, s1):
        return self.map.distances[s, s1]
    def h(self,node) : 
        # straight line distance 
        x_curr , y_curr = self.map.locations[node.state]
        x_goal , y_goal = self.map.locations[self.goal]
        return math.sqrt((x_curr - x_goal)**2 + (y_curr - y_goal)**2)


class CountCalls:
    """Delegate all attribute gets to the object, and count them in ._counts"""
    def __init__(self, obj):
        self._object = obj
        self._counts = Counter()
    def __getattr__(self, attr):
        self._counts[attr] += 1
        return getattr(self._object, attr)


def reportStatistics(methode, probleme):
    print(methode.__name__ + ':')
    prob = CountCalls(probleme)
    soln = methode(prob)
    counts = prob._counts
    counts.update(cost=soln.path_cost)
    print('{:9} nodes |{:9} goal |{:5} cost '.format(
          counts['result'], counts['is_goal'], counts['cost']))

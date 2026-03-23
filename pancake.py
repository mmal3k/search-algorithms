from base import Problem

class PancakeProblem(Problem) : 
    def __init__(self, initial=None, **kwds):
        super().__init__(initial, tuple(sorted(initial)), **kwds)
    def actions(self, state):
        return {i for i in range(2 , len(state) + 1)}
    def result(self, state, action):
        return  state[:action][::-1] + state[action:]
    def h(self, node):
        pairs = zip(node.state[:-1], node.state[1:])
        differing = map(lambda p: abs(p[0] - p[1]) > 1, pairs)
        return sum(differing)
    
    
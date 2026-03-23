import sys
from base import Failure, cutoff
from .DLS import depth_limited_search


def iterative_deepening_search(problem):
    "Do depth-limited search with increasing depth limits."
    for limit in range(sys.maxsize) : 
        result = depth_limited_search(problem , limit)  
        if result != cutoff : 
            return result 
    return Failure 

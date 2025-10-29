
import random
from typing import TypeVar, Generic, List

from graph import Edge, Graph

V = TypeVar('V')


class Result(Generic[V]):
    """
    A class for search results.

    If you found a result: `Result(True, start, goal, cost, path, iterations)`
    If no path was found: `Result(False, start, goal, -1, None, iterations)`
    """
    success : bool
    start : V
    goal : V
    cost : float
    path : List[Edge[V]]
    iterations : int
    elapsedTime : float = 0

    def __init__(self, success, start, goal, cost, path, iterations):
        self.success = success
        self.start = start
        self.goal = goal
        self.cost = cost
        self.path = path
        self.iterations = iterations

    def toString(self, withWeight):
        lines = []
        if self.iterations <= 0:
            lines += ["ERROR: You have to iterate over at least the starting state!"]
        lines += [
            f"Loop iterations: {self.iterations}",
            f"Elapsed time: {self.elapsedTime:.2f} s",
        ]
        if not self.success:
            lines += [f"No path found from {self.start} to {self.goal}"]
        else:
            lines += [f"Cost of path: {self.cost}"]
            if self.path is None:
                lines += ["WARNING: You have not implemented extractPath"]
            else:
                lines += [f"Number of edges: {len(self.path)}"]
                lines += [
                    " --> ".join(
                        ( "..." if len(self.path) > 10 and i == 5 
                        else f"{e.start} [{e.weight:.2f}]" if withWeight 
                        else f"{e.start}"
                        )
                        for i, e in enumerate(self.path)
                        if i <= 5 or i > len(self.path)-5
                    ) + f" --> {self.path[-1].end}"
                ]
                actualCost = sum(e.weight for e in self.path)
                if self.cost != actualCost:
                    lines += [f"WARNING: the actual path cost {actualCost} differs from the reported cost {self.cost}"]
        return '\n'.join(lines)

    def __str__(self):
        return self.toString(withWeight=False)


def searchRandom(graph:Graph[V], start:V, goal:V) -> Result[V]:
    """
    Perform a random walk in the graph, hoping to reach the goal.
    Warning: this method will give up if the random walk
    reaches a dead end or after 10,000 iterations.
    So a negative result does not mean there is no path.
    """
    iterations = 0
    cost = 0.0
    current = start
    path : List[Edge[V]] = []
    while iterations < 10_000:
        iterations += 1
        if current == goal:
            return Result(True, start, goal, cost, path, iterations)
        neighbours = graph.outgoingEdges(current)
        if len(neighbours) == 0:
            break
        edge = random.choice(neighbours)
        path.append(edge)
        cost += edge.weight
        current = edge.end
    return Result(False, start, goal, -1, None, iterations)



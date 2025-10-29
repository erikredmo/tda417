
from typing import TypeVar, Generic, List, Set, Optional
from dataclasses import dataclass
from functools import total_ordering

from graph import Edge, Graph
from priority_queue import PriorityQueue
from search_graph import Result
from search_ucs import UCSEntry, extractPath

V = TypeVar('V')


@total_ordering         # This means that we only have to define __lt__
# This means that we cannot modify elements after creation
@dataclass(frozen=True)
class AstarEntry(UCSEntry[V]):
    """
    Entries to put in the priority queues in `searchAstar`.
    This inherits all instance variables from `UCSEntry`, plus the ones added here.

    To create an instance: `AstarEntry(state, lastEdge, backPointer, costToHere, ...)`
    """
    # ---------- Task 3: A* search, priority queue entries --------------------#
    # For example, you can add new fields or constructors.
    estimatedTotal: float

    def __lt__(self, other: 'AstarEntry[V]') -> bool:
        """The entry `self` is strictly smaller than `other`."""
        return self.estimatedTotal < other.estimatedTotal
        ...
    # ---------- End task 3 ---------------------------------------------------#


def searchAstar(graph: Graph[V], start: V, goal: V) -> Result[V]:
    """
    Run the A* algorithm for finding the shortest path.
    """
    iterations = 0
    pqueue: PriorityQueue[AstarEntry[V]] = PriorityQueue()

    # ---------- Task 3: A* search, the main search algorithm -----------------#
    # Note: Every time you remove a state from the priority queue, you should increment `iterations`
    visited = set()
    estimatedCost = graph.guessCost(start, goal)
    first_entry = AstarEntry(start, lastEdge=None,
                             backPointer=None, costToHere=0, estimatedTotal=estimatedCost)
    pqueue.add(first_entry)

    while not pqueue.isEmpty():
        entry = pqueue.removeMin()
        iterations += 1
        if entry.state in visited:
            continue

        visited.add(entry.state)

        if entry.state == goal:
            return Result(
                True, start, goal, entry.costToHere, extractPath(entry), iterations)

        else:
            for edge in graph.outgoingEdges(entry.state):
                estimatedCost = entry.costToHere + \
                    edge.weight + graph.guessCost(edge.end, goal)
                new_entry = AstarEntry(
                    state=edge.end, lastEdge=edge, backPointer=entry, costToHere=entry.costToHere + edge.weight, estimatedTotal=estimatedCost)
                pqueue.add(new_entry)
    # Return this if you didn't find a path
    return Result(False, start, goal, -1, None, iterations)
    # ---------- End task 3 ---------------------------------------------------#

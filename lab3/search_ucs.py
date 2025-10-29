
from typing import TypeVar, Generic, List, Set, Optional
from dataclasses import dataclass
from functools import total_ordering

from graph import Edge, Graph
from priority_queue import PriorityQueue
from search_graph import Result

V = TypeVar('V')


@total_ordering         # This means that we only have to define __lt__
# This means that we cannot modify elements after creation
@dataclass(frozen=True)
class UCSEntry(Generic[V]):
    """
    Entries to put in the priority queues in `searchUCS`.

    To create an instance: `UCSEntry(state, lastEdge, backPointer, costToHere)`
    """
    state: V
    lastEdge: Optional[Edge[V]]           # None for the starting entry
    backPointer: Optional['UCSEntry[V]']  # None for the starting entry
    costToHere: float

    def __lt__(self, other: 'UCSEntry[V]') -> bool:
        """The entry `self` is strictly smaller than `other`."""
        return self.costToHere < other.costToHere


def searchUCS(graph: Graph[V], start: V, goal: V) -> Result[V]:
    """
    Run uniform-cost search for finding the shortest path.
    """
    # ---------- Task 1a+c: Uniform-cost search ----------------------------------#
    # Note: Every time you remove a state from the priority queue, you should increment `iterations`
    iterations = 0
    pqueue: PriorityQueue[UCSEntry[V]] = PriorityQueue()
    visited = set()

    first_entry = UCSEntry(start, lastEdge=None,
                           backPointer=None, costToHere=0)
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
                new_entry = UCSEntry(
                    state=edge.end, lastEdge=edge, backPointer=entry, costToHere=entry.costToHere + edge.weight)
                pqueue.add(new_entry)
    # Return this if you didn't find a path
    return Result(False, start, goal, -1, None, iterations)
    # ---------- End task 1a+c ------------------------------------------------#


def extractPath(entry: UCSEntry[V]) -> List[Edge[V]]:
    """
    Extracts the path from the start to the current priority queue entry.
    """
    # ---------- Task 1b: Extracting the path ---------------------------------#
    path = []
    while entry.backPointer is not None:
        path.append(entry.lastEdge)
        entry = entry.backPointer
    path.reverse()

    return path
    # ---------- End task 1b --------------------------------------------------#


from abc import ABC, abstractmethod
from typing import TypeVar, Generic, List, Set, Dict
from dataclasses import dataclass

V = TypeVar('V')

@dataclass(frozen=True) # This means that we cannot modify elements after creation
class Edge(Generic[V]):
    """
    A class for weighted directed edges.

    To create an instance: `Edge(start, end)` or `Edge(start, end, weight)`
    """
    start  : V
    end    : V
    weight : float = 1

    def reverse(self) -> 'Edge[V]':
        """return a new edge with the direction reversed"""
        return Edge(self.start, self.end, self.weight)

    def __str__(self):
        if self.weight == 1:
            return f"{self.start} ---> {self.end}"
        else:
            return f"{self.start} --[{self.weight:.2f}]-> {self.end}"


class Graph(ABC, Generic[V]):
    """
    An interface for directed graphs.
    
    Note that this interface differs from the graph interface in the course API:
    - it lacks several of the methods in the course API,
    - it has an additional method `guessCost`.
    """
    adjacencyList : Dict[V, List[Edge[V]]]

    def __init__(self):
        self.adjacencyList = {}

    def addVertex(self, v:V):
        self.adjacencyList.setdefault(v, [])

    def addEdge(self, e:Edge[V]):
        """
        Adds a directed edge (and its source and target vertices) to this edge-weighted graph.
        - Note: This does not test if the edge is already in the graph!
        """
        self.addVertex(e.start)
        self.addVertex(e.end)
        self.adjacencyList[e.start].append(e)

    @abstractmethod
    def vertices(self) -> Set[V]:
        """Returns the set of vertices of this graph."""

    @abstractmethod
    def outgoingEdges(self, v:V) -> List[Edge[V]]:
        """Returns a list of the graph edges that originate from the given vertex."""

    def numVertices(self) -> int:
        """Returns the number of vertices in this graph."""
        return len(self.vertices())

    def numEdges(self) -> int:
        """Returns the number of edges in this graph (warning: expensive to compute)."""
        return sum(len(self.outgoingEdges(v)) for v in self.vertices())

    def guessCost(self, v:V, w:V) -> float:
        """
        Returns the guessed best cost for getting from v to w.
        The default guessed cost is 0, this is always admissible.
        """
        return 0

    @abstractmethod
    def parseVertex(self, s:str) -> V:
        """
        Returns a vertex parsed from the given string
        
        This is really an operation associated with the vertex type V, not Graph,
        but there's no easy way to do that in Python.
        So the result is not related to the vertices currently contained in the graph.
        """



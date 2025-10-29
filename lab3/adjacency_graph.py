
import sys
import random
from typing import Dict, List
from pathlib import Path

from graph import Edge, Graph

Vertex = str

class AdjacencyGraph(Graph[Vertex]):
    """
    This is a class for a generic finite graph, with string vertices.
    - The edges are stored as an adjacency list as described in
      the course book and the lectures.
    - The graphs can be anything, such as a road map or a web link graph.
    - The graph can be read from a simple text file with one edge per line.
    """
    adjacencyList : Dict[Vertex, List[Edge]]

    def __init__(self):
        self.adjacencyList = {}

    @staticmethod
    def load(file:Path) -> 'AdjacencyGraph':
        """
        Creates a new graph with edges from a text file.
        The file should contain one edge per line, each on the form
        "from \\t to \\t weight" or "from \\t to" (where \\t == TAB).
        """
        graph = AdjacencyGraph()
        with open(file) as IN:
            for line in IN:
                line = line.strip()
                if line and not line.startswith('#'):
                    try:
                        frm, to = line.split('\t')
                        edge = Edge(frm, to)
                    except ValueError:
                        frm, to, wgt = line.split('\t')
                        edge = Edge(frm, to, float(wgt))
                    graph.addEdge(edge)
        return graph

    def addVertex(self, v:Vertex):
        self.adjacencyList.setdefault(v, [])

    def addEdge(self, e:Edge):
        """
        Adds a directed edge (and its source and target vertices) to this edge-weighted graph.
        - Note: This does not test if the edge is already in the graph!
        """
        self.addVertex(e.start)
        self.addVertex(e.end)
        self.adjacencyList[e.start].append(e)

    def vertices(self) -> set[Vertex]:
        return set(self.adjacencyList)

    def outgoingEdges(self, v:Vertex) -> List[Edge]:
        return self.adjacencyList.get(v, [])

    def numVertices(self) -> int:
        """Returns the number of vertices in this graph."""
        return len(self.adjacencyList)

    def numEdges(self) -> int:
        """Returns the number of edges in this graph (warning: expensive to compute)."""
        return sum(len(edges) for edges in self.adjacencyList.values())

    def parseVertex(self, s:str):
        return s

    def __str__(self):
        lines = [
            f"Adjacency graph with {self.numVertices()} vertices and {self.numEdges()} edges.",
            f"Random vertices with outgoing edges:",
        ]
        for start in random.sample(list(self.vertices()), 8):
            outgoing = self.outgoingEdges(start)
            if not outgoing:
                lines.append(f"{start} with no outgoing edges")
            elif all(e.weight == 1 for e in outgoing):
                lines.append(f"  {start} ---> " + ', '.join(e.end for e in outgoing))
            else:
                lines.append(f"  {start} ---> " + ', '.join(f"{e.end} [{e.weight:.2f}]" for e in outgoing))
        return '\n'.join(lines)


if __name__ == '__main__':
    try:
        _, file = sys.argv
    except ValueError:
        sys.exit(
            f"Usage: python {sys.argv[0]} <path-to-graph-file>\n"
            "This will load an adjacency graph and print it."
        )
    graph = AdjacencyGraph.load(Path(file))
    print(graph)


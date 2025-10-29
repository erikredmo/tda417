
import sys
import re
import random
from pathlib import Path
from typing import List, Collection

from graph import Edge, Graph
from point import Point


class GridGraph(Graph[Point]):
    """
    GridGraph is a 2D-map encoded as a bitmap, or an N x M matrix of characters.

    Some characters are passable, others denote obstacles.
    A verte is a point in the bitmap, consisting of an x- and a y-coordinate.
    This is defined by the helper class `Point`.
    You can move from each point to the eight point around it.
    The edge costs are 1.0 (for up/down/left/right) and sqrt(2) (for diagonal movement).
    The graph can be read from a simple ASCII art text file.
    """
    grid: List[str]
    width: int
    height: int

    # // Characters from Moving AI Lab:
    # //   . - passable terrain
    # //   G - passable terrain
    # //   @ - out of bounds
    # //   O - out of bounds
    # //   T - trees (unpassable)
    # //   S - swamp (passable from regular terrain)
    # //   W - water (traversable, but not passable from terrain)
    # // Characters from http://www.delorie.com/game-room/mazes/genmaze.cgi
    # //   | - +  walls
    # //   space  passable
    allowedChars = re.compile(r"^[.G@OTSW +|-]+$")
    passableChars = ".G "

    directions = [
        Point(x, y)
        for x in [-1, 0, 1] for y in [-1, 0, 1]
        if not (x == y == 0)
    ]

    def __init__(self, grid: List[str]):
        self.grid = grid
        self.height = len(self.grid)
        self.width = len(self.grid[0])
        assert all(len(
            row) == self.width for row in self.grid), "Malformed grid, row widths don't match."

    @staticmethod
    def load(file: Path) -> 'GridGraph':
        """
        Creates a new graph with edges from a text file.
        The file describes the graph as ASCII art,
        in the format of the graph files from the Moving AI Lab.
        """
        with open(file) as IN:
            grid = [
                line for line in IN.read().splitlines()
                if GridGraph.allowedChars.match(line)
            ]
        return GridGraph(grid)

    def passable(self, p: Point) -> bool:
        return (
            0 <= p.x < self.width and
            0 <= p.y < self.height and
            self.grid[p.y][p.x] in self.passableChars
        )

    def vertices(self):
        return {
            p for y in range(self.height) for x in range(self.width)
            for p in [Point(x, y)]
            if self.passable(p)
        }

    def outgoingEdges(self, p: Point):
        return [
            edge
            for dir in self.directions
            for edge in [Edge(p, p.add(dir), dir.euclideanNorm())]
            if self.passable(edge.end)
        ]

    def guessCost(self, p: Point, q: Point) -> float:
        """
        Returns the guessed best cost for getting from `p` to `q`.
        (the Euclidean distance between the points)
        """
        # ---------- Task 4: Guessing the cost, GridGraph ---------------------#
        return p.subtract(q).euclideanNorm()
        # ---------- End task 4 -----------------------------------------------#

    def parseVertex(self, s: str) -> Point:
        """
        Parse a point from the string representation `s`.
        For example, a valid string representation is "39:18".
        """
        return Point.parse(s)

    def toString(self, path: Collection[Point] = ()) -> str:
        lines = []
        for y, row in enumerate(self.grid):
            lines.append(''.join(
                '*' if Point(x, y) in path else p
                for x, p in enumerate(row)
            ))
        return '\n'.join(lines)

    def __str__(self):
        lines = [
            f"Bitmap graph of dimensions {self.width} x {self.height} pixels",
            self.toString(),
            "Random example points with outgoing edges:",
        ]
        for start in random.sample(list(self.vertices()), 8):
            outgoing = self.outgoingEdges(start)
            if not outgoing:
                lines.append(f"  {start} with no outgoing edges")
            else:
                lines.append(
                    f"  {start} ---> " + ', '.join(f"{e.end} [{e.weight:.2f}]" for e in outgoing))
        return '\n'.join(lines)


if __name__ == '__main__':
    try:
        _, file = sys.argv
    except ValueError:
        sys.exit(
            f"Usage: python {sys.argv[0]} <path-to-graph-file>\n"
            "This will load a grid graph and print it."
        )
    graph = GridGraph.load(Path(file))
    print(graph)


import sys
import random
from typing import Tuple
from dataclasses import dataclass

from graph import Edge, Graph
from point import Point


SEPARATOR = '/'

TILE_NAMES = (
    "_" + 
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ" +
    "0123456789" + 
    "abcdefghijklmnopqrstuvwxyz"
)

MOVES = [
    Point(-1, 0),
    Point(1, 0),
    Point(0, -1),
    Point(0, 1)
]


@dataclass(frozen=True)
class NPuzzleState:
    """    
    A possible state of the N-puzzle.

    We represent the tiles as numbers from 0 to N * N.
    The empty tile is represented by 0.

    The array `positions` stores the position of each tile.

    Optional task: try out different representations of states:
    - coding the positions as indices (sending a point p to p.y * N + p.x)
    - using an array `tiles` that stores the tile at each point
    - combinations (more space usage, but better runtime?)
    """
    N : int
    positions : Tuple[Point, ...]

    def swap(self, i:int, j:int) -> 'NPuzzleState':
        """Returns the state given by swapping the tiles `i` and `j`."""
        if i > j: 
            i, j = j, i
        assert 0 <= i < j < len(self.positions)
        return NPuzzleState(self.N,
            self.positions[:i] + 
            (self.positions[j],) + 
            self.positions[i+1:j] + 
            (self.positions[i],) + 
            self.positions[j+1:]
        )

    def shuffled(self) -> 'NPuzzleState':
        """Returns a randomly shuffled state."""
        return NPuzzleState(self.N,
            tuple(random.sample(self.positions, len(self.positions)))
        )

    def tiles(self) -> Tuple[Tuple[int, ...], ...]:
        """Returns the NxN-matrix of tiles of this state."""
        tls = [[0] * self.N for _ in range(self.N)]
        for i, p in enumerate(self.positions):
            tls[p.y][p.x] = i
        return tuple(tuple(t) for t in tls)

    def __str__(self):
        return SEPARATOR + SEPARATOR.join(
            ''.join(TILE_NAMES[i] for i in tl)
            for tl in self.tiles()
        ) + SEPARATOR

    @staticmethod
    def parse(s:str) -> 'NPuzzleState':
        rows = s.strip(SEPARATOR).split(SEPARATOR)
        N = len(rows)
        origin = Point(0, 0)
        positions = [origin] * (N*N)
        for y, row in enumerate(rows):
            assert len(row) == N
            for x, c in enumerate(row):
                i = TILE_NAMES.index(c)
                assert positions[i] == origin
                positions[i] = Point(x, y)
        return NPuzzleState(N, tuple(positions))


class NPuzzle(Graph[NPuzzleState]):
    N : int

    def __init__(self, N:int):
        assert 2 <= N <= 6, "We only support sizes of 2 <= N <= 6."
        self.N = N

    @staticmethod
    def load(N:str):
        return NPuzzle(int(N))

    def isValidPoint(self, p:Point) -> bool:
        """Return checks if the point `p` is valid (lies inside the matrix)."""
        return 0 <= p.x < self.N and 0 <= p.y < self.N

    def vertices(self):
        raise NotImplementedError()

    def outgoingEdges(self, state : NPuzzleState):
        emptyPos = state.positions[0]
        edges = []
        for move in MOVES:
            p = emptyPos.subtract(move)
            if self.isValidPoint(p):
                i = state.positions.index(p)
                newState = state.swap(0, i)
                edges.append(Edge(state, newState))
        return edges

    def guessCost(self, s: NPuzzleState, t: NPuzzleState) -> float:
        cost = 0
        for i in range(1, self.N * self.N):
            cost += s.positions[i].subtract(t.positions[i]).manhattanNorm()
        return cost

    def goalState(self) -> NPuzzleState:
        """
        Return the traditional goal state
        The empty tile is in the bottom right corner.
        """
        return NPuzzleState(self.N, tuple([
            Point(self.N-1, self.N-1)
        ] + [
            Point(i % self.N, i // self.N)
            for i in range(self.N * self.N - 1)
        ]))

    def parseVertex(self, s:str):
        return NPuzzleState.parse(s)

    def __str__(self):
        N = self.N
        goal = self.goalState()
        lines = [
            f"NPuzzle graph of size {N} x {N}.",
            f"States are {N} x {N} matrices of unique characters in " +
            f"'{TILE_NAMES[1]}'...'{TILE_NAMES[N*N-1]}', and '{TILE_NAMES[0]}' " +
            f"(for the empty tile); rows are interspersed with '{SEPARATOR}'.",
            f"The traditional goal state is: {goal}.",
            "Random example states with outgoing edges:",
        ]
        for _ in range(8):
            start = goal.shuffled()
            outgoing = self.outgoingEdges(start)
            lines.append(f"  {start} ---> " + ', '.join(str(e.end) for e in outgoing))
        return '\n'.join(lines)


if __name__ == '__main__':
    try:
        _, size = sys.argv
    except ValueError:
        sys.exit(
            f"Usage: python {sys.argv[0]} <puzzle-size>\n"
            "This will create an NPuzze graph of the given size and print it."
        )
    puzzle = NPuzzle(int(size))
    print(puzzle)


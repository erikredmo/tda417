
import math
from typing import NamedTuple


class Point(NamedTuple):
    """
    A class for two-dimensional points with integral coordinates.
    Used in GridGraph and NPuzzle.
    """
    x : int
    y : int

    def manhattanNorm(self) -> int:
        return abs(self.x) + abs(self.y)

    def euclideanNorm(self) -> float:
        return math.sqrt(self.x * self.x + self.y * self.y)

    def add(self, other:'Point') -> 'Point':
        return Point(self.x + other.x, self.y + other.y)

    def subtract(self, other:'Point') -> 'Point':
        return Point(self.x - other.x, self.y - other.y)

    def __str__(self):
        return f"{self.x}:{self.y}"

    @staticmethod
    def parse(s:str) -> 'Point':
        return Point(*map(int, s.split(':')))



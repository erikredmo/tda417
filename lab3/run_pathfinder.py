
import time
from argparse import ArgumentParser

from adjacency_graph import AdjacencyGraph
from npuzzle import NPuzzle, NPuzzleState
from point import Point
from gridgraph import GridGraph
from wordladder import WordLadder
from search_graph import searchRandom
from search_ucs import searchUCS
from search_astar import searchAstar

ALGORITHMS = {
    'random': searchRandom,
    'ucs': searchUCS,
    'astar': searchAstar,
}

GRAPHTYPES = {
    'adjacencygraph': (AdjacencyGraph, lambda vertex:vertex),
    'npuzzle':        (NPuzzle,        NPuzzleState.parse),
    'gridgraph':      (GridGraph,      Point.parse),
    'wordladder':     (WordLadder,     lambda word:word),
}


def search(algorithm, graph, start, goal, show_solution=True):
    print(f"Searching: {start} --> {goal}")
    startTime = time.time()
    result = algorithm(graph, start, goal)
    result.elapsedTime = time.time() - startTime
    print(result)
    print()
    if show_solution and result.success and result.path and hasattr(graph, 'toString'):
        path = [result.path[0].start] + [e.end for e in result.path]
        print(graph.toString(path))
        print()


def run_queries(algorithm, parse_vertex, graph, queries):
    for start, goal in queries:
        start = parse_vertex(start)
        goal = parse_vertex(goal)
        search(algorithm, graph, start, goal)


def run_interactive(algorithm, parse_vertex, graph):
    print(graph)
    print()
    while True:
        start = input("Start: ")
        if not start.strip():
            break
        goal = input("Goal: ")
        print()
        try:
            start = parse_vertex(start.strip())
            goal = parse_vertex(goal.strip())
        except Exception as e:
            print("Parse error!")
            print(e)
            print()
        else:
            search(algorithm, graph, start, goal)


def main(args):
    algo = args.algorithm.lower()
    algorithm = None
    for algo_ in ALGORITHMS:
        if algo_.startswith(algo):
            algorithm = ALGORITHMS[algo_]
    assert algorithm

    gtype = args.graphtype.lower()
    graphtype = None
    for gtype_ in GRAPHTYPES:
        if gtype_.startswith(gtype):
            graphtype, parse_vertex = GRAPHTYPES[gtype_]
    assert graphtype and parse_vertex  # type: ignore

    graph = graphtype.load(args.graph)

    if not args.queries:
        run_interactive(algorithm, parse_vertex, graph)
    
    else:
        assert len(args.queries) % 2 == 0
        queries = [tuple(args.queries[i:i+2]) for i in range(0, len(args.queries), 2)]
        run_queries(algorithm, parse_vertex, graph, queries)


parser = ArgumentParser(description='Finding the shortest path in a graph')
parser.add_argument('algorithm', help='search algorithm to test (r/u/a)')
parser.add_argument('graphtype', help='type of graph (a/w/n/g)')
parser.add_argument('graph', help='the graph itself')
parser.add_argument('queries', nargs='*', help='list of start and goal states')

if __name__ == '__main__':
    main(parser.parse_args())



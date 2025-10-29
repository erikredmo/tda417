
import sys
import math
import random
from pathlib import Path
from typing import Set

from graph import Edge, Graph

Word = Char = str


class WordLadder(Graph[Word]):
    """
    A graph that encodes word ladders.

    The class does not store the full graph in memory, just a dictionary of words.
    The edges are then computed on demand.
    """
    dictionary: Set[Word]
    alphabet: Set[Char]

    def __init__(self):
        self.dictionary = set()
        self.alphabet = set()

    def addWord(self, word: Word):
        """
        Adds the `word` to the dictionary if it only contains letters.
        The word is converted to lowercase.
        """
        if word.isalpha():
            word = word.lower()
            self.dictionary.add(word)
            self.alphabet.update(word)

    @staticmethod
    def load(file: Path) -> 'WordLadder':
        """
        Creates a new word ladder graph from the given dictionary file.
        The file should contain one word per line, except lines starting with "#".
        """
        ladder = WordLadder()
        with open(file) as IN:
            for line in IN:
                line = line.strip()
                if line and not line.startswith('#'):
                    ladder.addWord(line)
        return ladder

    def vertices(self):
        return self.dictionary

    def outgoingEdges(self, word: Word):
        """
        Returns a list of the graph edges that originate from `word`.
        """

        # At your disposal are the following two instance variables:
        # ---------- Task 2: Outgoing edges, Wordladder -----------------------#
        edgeList = []
        word_storage = word
        # Loopar igenon ordet med index för att kunna bryta upp i lista och joina sen igen
        for letter1 in range(len(word)):
            # Byter ut varje bokstav i ordet (en åt gången) mot en bokstav i alfabetet
            for letter2 in self.alphabet:
                wordList = [x for x in word]
                wordList[letter1] = letter2
                word = "".join(wordList)

                if word in self.dictionary:
                    if word != word_storage:
                        edgeList.append(Edge(word_storage, word))
                        word = word_storage
                    else:
                        word = word_storage
                else:
                    word = word_storage  # Gör ordet till orginal igen
        return edgeList
        # ---------- End task 2 -----------------------------------------------#

    def guessCost(self, w1: Word, w2: Word) -> float:
        """
        Returns the guessed best cost for getting from `w1` to `w2`.
        (the number of differing character positions)
        """

        # ---------- Task 4: Guessing the cost, Wordladder --------------------#
        counter = 0
        for letter_index in range(len(w1)):
            if w2[letter_index]:
                if w1[letter_index] != w2[letter_index]:
                    counter += 1
        return counter
        # ---------- End task 4 -----------------------------------------------#

    def parseVertex(self, s: str) -> Word:
        return s

    def __str__(self):
        lines = [
            f"Word ladder graph with {self.numVertices()} words",
            f"Alphabet: {''.join(sorted(self.alphabet))}",
            "Random example words with ladder steps:",
        ]
        for start in random.sample(list(self.dictionary), 8):
            outgoing = self.outgoingEdges(start)
            if not outgoing:
                lines.append(f"  {start} with no outgoing edges")
            else:
                lines.append(f"  {start} ---> " +
                             ', '.join(e.end for e in outgoing))
        return '\n'.join(lines)


if __name__ == '__main__':
    try:
        _, dictionary = sys.argv
    except ValueError:
        sys.exit(
            f"Usage: python {sys.argv[0]} <path-to-dictionary>\n"
            "This will create a word ladder graph from a dictionary and print it."
        )
    ladder = WordLadder.load(Path(dictionary))
    print(ladder)

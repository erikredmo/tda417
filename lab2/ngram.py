import re
from typing import Tuple
from dataclasses import dataclass


@dataclass
class Ngram:
    words: Tuple[str]

    def __hash__(self):
        # return hash(self.words)

        # Bad hash function:
        # Adds the character codes of all characters in the n-gram.

        # Note: 'ord' gives the character code of a character.
        # e.g. ord('A') returns 65

        # result = 0
        # for word in self.words:
        #     for char in word:
        #         result += ord(char)
        # return result

        # Now you make a better one!
        result = 0
        for word in self.words:
            for char_i in range(len(word)):
                if char_i == len(word)-1:
                    result = 37*result + ord(word[char_i])
                result = 37*result + ord(word[char_i])
        return result


def make_ngrams(string, n=5):
    """Return all n-grams of a given string (default n=5)."""

    # Split the string into lower-case words
    words = re.split("\\W", string.lower())

    words = [word for word in words if len(word) > 0]  # tar bort mellanrum?

    # Produce the n-grams
    ngrams = [words[i:i+n] for i in range(len(words))]

    # The last few words in the string will give "n-grams" of length
    # less than n - remove them
    ngrams = [ngram for ngram in ngrams if len(ngram) == n]
    return [Ngram(tuple(ngram)) for ngram in ngrams]

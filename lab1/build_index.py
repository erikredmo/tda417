#!/usr/bin/env python3

import sys
from argparse import ArgumentParser, Namespace
from pathlib import Path
from mmap import mmap
from functools import cmp_to_key

from util import ProgressBar, DiskBytesArray, DiskIntArray, DiskIntArrayBuilder
from sort import SortKey, insertion_sort, quicksort, median_of_three, take_first_pivot, random_pivot


###############################################################################
# Build the index

def build_suffix_array(textfile: Path, indexfile: Path, args: Namespace):
    """
    Find word start positions, and then sort them lexicographically.
    """
    collect_corpus_positions(textfile, indexfile)
    sort_suffix_array(textfile, indexfile, args.cutoff)
    test_sortedness(textfile, indexfile)


def collect_corpus_positions(textfile: Path, indexfile: Path):
    """
    Find all positions in the `textfile` where a word starts,
    and add them to the `indexfile`.
    """
    with DiskBytesArray(textfile) as text:
        with DiskIntArrayBuilder(indexfile) as index:
            for pos, byte in enumerate(ProgressBar(text, desc="Collecting positions"), start=0):
                if byte.isalnum() and not text[pos-1:pos].isalnum():
                    index.append(pos)


###############################################################################
# Sorting
# def quicksort(array: SortableSequence, key: SortKey, pivotselector: PivotSelector, cutoff: int = 0):
# def insertion_sort(array: SortableSequence, key: SortKey):
def sort_suffix_array(textfile: Path, indexfile: Path, cutoff: int):
    """
    Sorts the index file alphabetically according to positions in the text file.
    """
    with DiskBytesArray(textfile) as text:
        with DiskIntArray(indexfile) as suffixarray:
            quicksort(suffixarray, take_prefix(text),
                      median_of_three, cutoff=cutoff)
            insertion_sort(suffixarray, exact_compare(text))


# 100 works fine for both CPython and PyPy
COMPARE_BUFFER_SIZE = 100


def take_prefix(text: mmap) -> SortKey:
    """
    Creates a sort key that returns {COMPARE_BUFFER_SIZE} bytes.
    """
    def key(pos: int) -> bytes:
        return text[pos:pos+COMPARE_BUFFER_SIZE]
    return key


def exact_compare(text: mmap) -> SortKey:
    """
    Creates a sort key that compares text positions exactly
    (much slower than `take_prefix`).
    """
    def key(pos1: int, pos2: int) -> int:
        if pos1 == pos2:
            return 0
        while True:
            bytes1 = text[pos1:pos1+COMPARE_BUFFER_SIZE]
            bytes2 = text[pos2:pos2+COMPARE_BUFFER_SIZE]
            if bytes1 != bytes2:
                return -1 if bytes1 < bytes2 else 1
            pos1 += COMPARE_BUFFER_SIZE
            pos2 += COMPARE_BUFFER_SIZE
    return cmp_to_key(key)


###############################################################################
# Testing

def test_sortedness(textfile: Path, indexfile: Path):
    """
    Tests that the index file is a correct suffix array for the text file.
    """
    errs = 0
    with DiskBytesArray(textfile) as text:
        with DiskIntArray(indexfile) as index:
            key = exact_compare(text)
            left = 0
            leftKey = key(left)
            for i, right in enumerate(ProgressBar(index[1:], desc="Testing sortedness"), 1):
                rightKey = key(right)
                if not leftKey < rightKey:
                    lstr = text[left: left+20]
                    rstr = text[right: right+20]
                    if errs < 10:
                        print(
                            f"# Error in position {i}:  {lstr}  >=  {rstr}", file=sys.stderr)
                    errs += 1
                left = right
                leftKey = rightKey
    if errs:
        sys.exit(f"{errs} ordering errors!")


###############################################################################
# Main function

def main(args: Namespace):
    indexfile: Path = args.textfile.with_suffix(args.suffix)
    build_suffix_array(args.textfile, indexfile, args)


SORTING_CUTOFF = 10_000
INDEX_SUFFIX = '.ix'

parser = ArgumentParser(description='Search tool for text files')
parser.add_argument('--suffix', default=INDEX_SUFFIX,
                    help=f'suffix of index file (default: {INDEX_SUFFIX})')
parser.add_argument('--cutoff', type=int, default=SORTING_CUTOFF,
                    help=f"cutoff when to resort to Python's built-in sort (default: {SORTING_CUTOFF:_d})")
parser.add_argument('textfile', type=Path,
                    help='text file (utf-8 encoded)')


if __name__ == '__main__':
    main(parser.parse_args())

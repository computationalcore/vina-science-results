"""Check a binary constant weight code: python3 check_code.py FILE LENGTH DISTANCE WEIGHT"""
import sys
from itertools import combinations

path, n, d, w = sys.argv[1], *map(int, sys.argv[2:5])
words = [line.strip() for line in open(path) if line.strip()]
assert all(len(x) == n and set(x) <= {"0", "1"} for x in words), "a line is not a word of this length"
assert len(set(words)) == len(words), "a word appears twice"
assert all(x.count("1") == w for x in words), "a word has another weight"
least = min((int(a, 2) ^ int(b, 2)).bit_count() for a, b in combinations(words, 2))
assert least >= d, f"two words are at distance {least}"
print(f"OK: {len(words)} words, length {n}, weight {w}, least distance {least}")

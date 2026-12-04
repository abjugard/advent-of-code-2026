from santas_little_helpers import day, get_data, timed
from santas_little_submission_helper import submit_answer
from santas_little_utils import *
from santas_little_classes import *
from collections import Counter, defaultdict, deque
from itertools import combinations, combinations_with_replacement, permutations
from functools import cache
from math import ceil
import networkx as nx
import re

today = day(2026, 4)


def letters(pattern):
  char_seen = []
  for char in pattern:
    if char not in char_seen and char != '?':
      char_seen.append(char)
  return char_seen


def shortest_repeating(pattern):
  cs = letters(pattern)
  if len(cs) <= 1:
    return 1
  p = pattern.replace("?", " ").strip().replace(" ", ".")
  # print(p, cs)
  for l in range(1, len(pattern)):
    for cand in product(cs, repeat=l):
      c = ''.join(cand)
      if re.match(p, c*int(ceil(len(p)/len(c)))):
        return l
  return len(pattern)


def part1(inp):
  res = 0
  for l in inp:
    res += shortest_repeating(l)
  print(res)
  return res


def part2(inp):
  res = 0
  for l in inp:
    print(l)
  print(res)
  # return res


def main():
  inp = list(get_data(today))
  star1 = part1(inp)
  print(f'{today} star 1 = {star1}')
  submit_answer(today, star1, level=1)
  star2 = shortest_repeating(''.join(inp))
  print(f'{today} star 2 = {star2}')
  submit_answer(today, star2, level=2)


if __name__ == '__main__':
  timed(main)

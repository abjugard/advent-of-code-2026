from santas_little_helpers import day, get_data, timed
from collections import Counter

today = day(2026, 2)

PATTERN = 'roygbvroygbv'


def execute_program(pgm):
  pos = 0
  for n in pgm:
    pos += PATTERN[(pos % 6)+1:].find(n) + 1
  return pos


def runtime_extender(initial_pgm):
  counts = Counter(initial_pgm)
  new_pgm = ''
  for c in reversed(PATTERN[1:7]):
    new_pgm += c*counts[c]
  return new_pgm


def main():
  initial_pgm = next(get_data(today))
  print(f'{today} star 1 = {execute_program(initial_pgm)}')
  print(f'{today} star 2 = {execute_program(runtime_extender(initial_pgm))}')


if __name__ == '__main__':
  timed(main)

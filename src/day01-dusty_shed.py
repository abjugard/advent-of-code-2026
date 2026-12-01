from santas_little_helpers import day, get_data, timed
from collections import Counter

today = day(2026, 1)


def main():
  instructions = get_data(today, int)
  c = [(v, k) for k, v in Counter(instructions).items()]
  c2 = sorted(c, reverse=True)
  star1 = c2[0][1]*c2[1][1]*c2[2][1]
  c2 = sorted(c)
  star2 = c2[0][1]*c2[1][1]*c2[2][1]
  print(f'{today} star 1 = {star1}')
  print(f'{today} star 2 = {star2}')


if __name__ == '__main__':
  timed(main)

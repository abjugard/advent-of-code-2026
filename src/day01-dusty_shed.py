from santas_little_helpers import day, get_data, timed
from santas_little_utils import mul
from collections import Counter
from operator import itemgetter

today = day(2026, 1)


def main():
  crate_counts = Counter(get_data(today, int))
  ordered_items = [v for v, _ in sorted(crate_counts.items(), key=itemgetter(1))]
  print(f'{today} star 1 = {mul(ordered_items[-3:])}')
  print(f'{today} star 2 = {mul(ordered_items[:3])}')


if __name__ == '__main__':
  timed(main)

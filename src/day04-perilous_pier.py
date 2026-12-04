from santas_little_helpers import day, get_data, timed

today = day(2026, 4)


def letters(pattern):
  char_seen = []
  for char in pattern:
    if char not in char_seen and char != '?':
      char_seen.append(char)
  return char_seen


def shortest_repeating(pattern):
  for l in range(1, len(pattern)):
    for pos in range(l):
      cs = letters(pattern[pos::l])
      if len(cs) > 1:
        break
    else:
      return l
  return len(pattern)


def main():
  patterns = list(get_data(today))
  print(f'{today} star 1 = {sum(map(shortest_repeating, patterns))}')
  print(f'{today} star 2 = {shortest_repeating(''.join(patterns))}')


if __name__ == '__main__':
  timed(main)

from santas_little_helpers import day, get_data, timed

today = day(2026, 5)


def append(n):
  def append_inner(i):
    return i*10 + n
  return append_inner


def divide(n):
  def divide_inner(i):
    return i // n
  return divide_inner


def times(n):
  def times_inner(i):
    return i * n
  return times_inner


def replace(l, r):
  def replace_inner(i):
    s = str(i)
    if l in s:
      return int(s.replace(l, r))
    return i
  return replace_inner


def backspace(i):
  if i < 10:
    return 0
  return i // 10


def octal(i):
  return int(oct(i)[2:])


def microwave_math(buttons):
  to_check, seen, depth = {0}, {0}, 0
  while to_check:
    if depth == 3:
      yield sum(seen)
    to_check = {
      result
        for value in to_check
        for button in buttons
        if (result := button(value)) < 10_000
    } - seen
    seen |= to_check
    depth += 1
  yield sum(seen)


def parse(line):
  btns = []
  for button in line.split():
    match [*button][1:-1]:
      case n,:        btns += [append(int(n))]
      case '*', n:    btns += [times(int(n))]
      case '/', n:    btns += [divide(int(n))]
      case 'b', *_:   btns += [backspace]
      case 'o', *_:   btns += [octal]
      case l, *_ , r: btns += [replace(l, r)]
  return btns


def main():
  buttons = next(get_data(today, parse))
  star = microwave_math(buttons)
  print(f'{today} star 1 = {next(star)}')
  print(f'{today} star 2 = {next(star)}')


if __name__ == '__main__':
  timed(main)

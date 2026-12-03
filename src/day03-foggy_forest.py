from santas_little_helpers import day, get_data, timed
from santas_little_utils import build_dict_map, all_points

today = day(2026, 3)
blocks = set()


def get_frame(x, y, d):
  e  = x+d, y
  s  = x,   y+d
  se = x+d, y+d
  return (x, y), e, s, se


def rotate_square(p, e, s, se, d):
  x,    y    = p
  e_x,  e_y  = e
  s_x,  s_y  = s
  se_x, se_y = se
  for rd in range(1, d):
    if (pd := (x+rd, y)) not in blocks:       continue
    if (ed := (e_x, e_y+rd)) not in blocks: continue
    if (sd := (s_x, s_y-rd)) not in blocks: continue
    if (sed := (se_x-rd, se_y)) in blocks:
      yield pd, ed, sd, sed


def find_squares(x, y, rem_dim, rotate=False):
  w_rem, h_rem = rem_dim
  rem = min(rem_dim)
  for d in range(1, rem):
    p, e, s, se = get_frame(x, y, d)

    if rotate:
      for rot_frame in rotate_square(p, e, s, se, d):
        yield rot_frame

    if p not in blocks: continue
    if e not in blocks: continue
    if s not in blocks: continue
    if se in blocks:
      yield p, e, s, se


def count_blocks(w, h, points, rotate=False):
  res = set()
  for x, y in points:
    res |= set(find_squares(x, y, (w-x, h-y), rotate))
  return len(res)


def main():
  global blocks
  the_map, dimensions = build_dict_map(get_data(today), criteria='#')
  blocks = set(the_map.keys())
  print(f'{today} star 1 = {count_blocks(*dimensions, blocks)}')
  print(f'{today} star 2 = {count_blocks(*dimensions, all_points(*dimensions), rotate=True)}')


if __name__ == '__main__':
  timed(main)

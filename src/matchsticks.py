"""Clue 5: a matchstick puzzle that works out to the year.
The page shows a WRONG sum like 45x44+39=2018 drawn in matchsticks. Moving exactly one match makes it true,
and the corrected right-hand side is the year. Every puzzle is checked by brute force over all single-match
moves: exactly one move gives a true sum, and the shown (wrong) answer is never the year itself."""
import random

# seven segments: 0 top, 1 top-right, 2 bottom-right, 3 bottom, 4 bottom-left, 5 top-left, 6 middle
DIGITS = {'0': {0,1,2,3,4,5}, '1': {1,2}, '2': {0,1,6,4,3}, '3': {0,1,6,2,3}, '4': {5,6,1,2}, '5': {0,5,6,2,3},
          '6': {0,5,6,4,3,2}, '7': {0,1,2}, '8': {0,1,2,3,4,5,6}, '9': {0,1,2,3,5,6}}
OPS = {'+': {7, 8}, '-': {7}}          # 7 horizontal, 8 vertical; 'x' and '=' are never touched
SYM = {frozenset(v): k for k, v in {**DIGITS, **OPS}.items()}
SEGS = {**DIGITS, **OPS}

def true_sum(s):
    """s like '45x44+39=2018' -> is it a correct sum with no leading zeros?"""
    lhs, rhs = s.split('=')
    nums = lhs.replace('+', ' ').replace('-', ' ').replace('x', ' ').split() + [rhs]
    if any(len(n) > 1 and n[0] == '0' for n in nums): return False
    a, rest = lhs.split('x')
    op = '+' if '+' in rest else '-'
    b, c = rest.split(op)
    v = int(a) * int(b) + (int(c) if op == '+' else -int(c))
    return v == int(rhs)

def moves(s):
    """Every string reachable by moving exactly one match."""
    out = set()
    pos = [i for i, ch in enumerate(s) if ch in SEGS]
    for i in pos:
        for seg in SEGS[s[i]]:
            rem = set(SEGS[s[i]]) - {seg}
            ok = frozenset(rem) in SYM                      # the match may also move within the same digit (2 -> 3)
            t = list(s)
            if ok: t[i] = SYM[frozenset(rem)]
            for j in (pos if ok else [i]):
                base = rem if j == i else set(SEGS[t[j]])
                pool = range(7) if s[j] in DIGITS else (7, 8)
                for add in pool:
                    if add in base or (j == i and add == seg): continue
                    new = frozenset(base | {add})
                    if new not in SYM: continue
                    u = list(t); u[j] = SYM[new]
                    out.add(''.join(u))
    out.discard(s)
    return out

def puzzles(y):
    """All good puzzles for year y: (shown wrong sum, true sum)."""
    res = []
    for a in range(31, 66):
        for b in range(a, 66):
            for op in '+-':
                c = y - a * b if op == '+' else a * b - y
                if not 10 <= c <= 99: continue
                truth = f'{a}x{b}{op}{c}={y}'
                for shown in moves(truth):
                    rhs = shown.split('=')[1]
                    if rhs == str(y) or true_sum(shown): continue     # the misplaced match must sit in the answer
                    if not 1900 <= int(rhs) <= 2099: continue         # the decoy should still look like a year
                    fixes = [m for m in moves(shown) if true_sum(m)]
                    if fixes == [truth]: res.append((shown, truth))
    return sorted(res)

def assign(years):
    """One puzzle per round; rounds that share a year get different puzzles."""
    used, out = set(), []
    for y in years:
        opts = [p for p in puzzles(y) if p[0] not in used]
        assert opts, f'no matchstick puzzle for {y}'
        p = random.Random(y * 7 + len(used)).choice(opts)
        used.add(p[0]); out.append(p[0])
    return out

if __name__ == '__main__':
    import sys; sys.path.insert(0, '.')
    from spec import ROUNDS
    for r, p in zip(ROUNDS, assign([r['y'] for r in ROUNDS])): print(r['y'], '|', p)

"""Maths-riddle hints: each one has exactly one answer between 1990 and 2026 (checked by brute force)."""
import math
LO, HI = 1990, 2026
def digits(y): return [int(c) for c in str(y)]
def isprime(n): return n > 1 and all(n % p for p in range(2, int(n ** .5) + 1))
def roman(n):
    out = ''
    for v, s in ((1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')):
        while n >= v: out += s; n -= v
    return out
def pair(y):  # two-digit factor pair closest to the square root
    for a in range(int(y ** .5), 9, -1):
        if y % a == 0 and 10 <= y // a <= 99 and a >= 10: return a, y // a
    return None

def tprop(y):  # a describable property of the last two digits
    n = y % 100
    if n > 1 and isprime(n): return 'prime number'
    if n > 1 and math.isqrt(n) ** 2 == n: return 'square number'
    return None
def mult(y):  # a small divisor (not 2, 3, 5, 9 or 10, which are too easy) that pins the year down with the digit sum
    for k in (4, 6, 7, 8, 11, 12, 13):
        if y % k == 0 and [x for x in range(LO, HI + 1) if x % k == 0 and sum(digits(x)) == sum(digits(y))] == [y]: return k
    return None

# Each template: y -> (text, predicate) or None when it doesn't apply to y.
T = [
 lambda y: (f"Double my last two digits and add 7. You get {2*(y%100)+7}.", lambda x, v=2*(y%100)+7: 2*(x%100)+7 == v) if y % 100 else None,
 lambda y: (f"I am {pair(y)[0]} × {pair(y)[1]}.", lambda x: x == y) if pair(y) else None,
 lambda y: (f"My four digits add up to {sum(digits(y))}, and I end in {y%10}.", lambda x, s=sum(digits(y)), e=y%10: sum(digits(x)) == s and x % 10 == e),
 lambda y: (f"I'm a prime number, and my digits add up to {sum(digits(y))}.", lambda x, s=sum(digits(y)): isprime(x) and sum(digits(x)) == s) if isprime(y) else None,
 lambda y: (f"Multiply my last two digits by 3, then subtract 4. You get {3*(y%100)-4}.", lambda x, v=3*(y%100)-4: 3*(x%100)-4 == v) if y % 100 > 1 else None,
 lambda y: (f"My last two digits make a {tprop(y)}, and all four of my digits add up to {sum(digits(y))}.",
            lambda x, p=tprop(y), s=sum(digits(y)): tprop(x) == p and sum(digits(x)) == s) if tprop(y) else None,
 lambda y: (f"Multiply my last two digits together and you get {(y//10%10)*(y%10)}; add all four of my digits and you get {sum(digits(y))}.",
            lambda x, p=(y//10%10)*(y%10), s=sum(digits(y)): (x//10%10)*(x%10) == p and sum(digits(x)) == s) if y % 10 and y//10 % 10 else None,
 lambda y: (f"I'm a multiple of {mult(y)}, and my digits add up to {sum(digits(y))}.",
            lambda x, k=mult(y), s=sum(digits(y)): x % k == 0 and sum(digits(x)) == s) if mult(y) else None,
 lambda y: (f"In Roman numerals I'm written {roman(y)}.", lambda x: x == y),
 lambda y: (f"Flip my last two digits and you get {str(y%100).zfill(2)[::-1]}; all four of my digits add up to {sum(digits(y))}.",
            lambda x, r=str(y%100).zfill(2)[::-1], s=sum(digits(y)): str(x%100).zfill(2)[::-1] == r and sum(digits(x)) == s) if (y % 100) % 11 else None,
]

def options(y):
    """All templates (index, text) whose only answer in LO..HI is y."""
    out = []
    for k, t in enumerate(T):
        r = t(y)
        if r and [x for x in range(LO, HI + 1) if r[1](x)] == [y]: out.append((k, r[0]))
    return out

def assign(years):
    """One riddle per round: spread the templates evenly, never the same template twice for one year."""
    used, by_year, res = [0] * len(T), {}, []
    for i, y in enumerate(years):
        opts = [o for o in options(y) if o[0] not in by_year.get(y, set())]
        k, text = min(opts, key=lambda o: (used[o[0]], (o[0] * 7 + y) % len(T)))
        used[k] += 1; by_year.setdefault(y, set()).add(k); res.append(text)
    return res

if __name__ == '__main__':
    import sys; sys.path.insert(0, '.')
    from spec import ROUNDS
    for r, h in zip(ROUNDS, assign([r['y'] for r in ROUNDS])): print(r['y'], '|', h)

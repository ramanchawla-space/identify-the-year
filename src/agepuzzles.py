"""Clue 5: an age riddle whose answer is the year.
Each round gets a short family story ("Grandma was born in 1952... in the mystery year she is exactly 3 times
as old as her grandson...") built so that the mystery year is the round's year. Every riddle is checked by brute
force over 1900-2100: exactly one year fits, and it is the right one. The year itself never appears in the text."""
import random

PARENTS = [('Grandma Rosa', 'her grandson Leo'), ('Uncle Raj', 'his nephew Arjun'), ('Aunt Mei', 'her niece Lily'),
           ('Grandpa Joe', 'his granddaughter Mia'), ('Nonna Lucia', 'her grandson Marco'), ('Dad', 'his son Sam'),
           ('Mum', 'her daughter Zoe'), ('Grandad Ken', 'his grandson Noah'), ('Auntie Priya', 'her nephew Dev'),
           ('Papa Hugo', 'his daughter Chloe')]
PAIRS = [('Ella', 'her brother Max'), ('Omar', 'his sister Sara'), ('Kenji', 'his brother Taro'),
         ('Anna', 'her sister Ruby'), ('Jack', 'his cousin Ollie'), ('Isla', 'her brother Finn'),
         ('Ravi', 'his sister Asha'), ('Sofia', 'her cousin Luca')]
SOLO = ['Grandma Rosa', 'Uncle Raj', 'Aunt Mei', 'Grandpa Joe', 'Nonna Lucia', 'Captain Ahmed', 'Coach Bella',
        'Professor Kim', 'Chef Pierre', 'Auntie Priya']
TIMES = {2: 'twice', 3: 'three times', 4: 'four times', 5: 'five times', 6: 'six times'}
YEARS = range(1900, 2101)


def first(name): return name.split()[-1]


def ratio(y, rng):
    """Parent born in B, child born when the parent was D; in year y the parent is k times the child's age."""
    p, c = rng.choice(PARENTS)
    for _ in range(500):
        k = rng.choice([2, 3, 4, 5])
        child = rng.randint(6, 30)
        D = child * (k - 1)
        if not 20 <= D <= 70: continue
        B = y - child * k
        if B < 1900: continue
        text = (f"{p} was born in {B}. {first(c)} was born the year {first(p)} turned {D}. "
                f"In the mystery year, {first(p)} is exactly {TIMES[k]} as old as {first(c)}. What year is it?")
        fits = lambda x: x - B - D > 0 and x - B == k * (x - B - D)
        how = f"{first(c)} is {child} and {first(p)} is {child * k} ({D} + {child}), so {B} + {child * k} = {y}."
        return text, fits, how


def siblings(y, rng):
    """Older child born in B, younger D years later; in year y their ages add up to S."""
    a, b = rng.choice(PAIRS)
    for _ in range(500):
        D = rng.randint(2, 9)
        young = rng.randint(5, 40)
        B = y - young - D
        S = 2 * young + D
        text = (f"{a} was born in {B}, and {b} came along {D} years later. "
                f"In the mystery year, their ages add up to exactly {S}. What year is it?")
        fits = lambda x: x - B - D > 0 and (x - B) + (x - B - D) == S
        how = f"{a} is {young + D} and {first(b)} is {young} ({young + D} + {young} = {S}), so {B} + {young + D} = {y}."
        return text, fits, how


def half(y, rng):
    """Born in B; N years before the mystery year they were half the age they will be M years after it."""
    p = rng.choice(SOLO)
    for _ in range(500):
        N, M = rng.randint(5, 25), rng.randint(2, 20)
        age = 2 * N + M
        B = y - age
        if B < 1900 or age > 95: continue
        text = (f"{p} was born in {B}. {N} years before the mystery year, {first(p)}'s age was exactly half of what "
                f"it will be {M} years after it. What year is it?")
        fits = lambda x: x - B - N > 0 and 2 * (x - B - N) == (x - B) + M
        how = f"{first(p)} is {age}: {N} years earlier {age - N}, {M} years later {age + M}. So {B} + {age} = {y}."
        return text, fits, how


def two_ratios(y, rng):
    """In year y the parent is k times the child's age; M years later only j times. The child was born in B."""
    p, c = rng.choice(PARENTS)
    for _ in range(2000):
        k, j = rng.choice([(3, 2), (4, 2), (5, 3), (4, 3), (5, 2), (6, 3), (7, 4)])
        M = rng.randint(2, 30)
        if (M * (j - 1)) % (k - j): continue
        child = M * (j - 1) // (k - j)
        if not 3 <= child <= 25 or not 20 <= child * (k - 1) <= 60: continue
        B = y - child
        text = (f"In the mystery year, {p} is {TIMES[k]} as old as {c}. {M} years later, {first(p)} will be only "
                f"{TIMES[j]} as old. {first(c)} was born in {B}. What year is it?")
        fits = lambda x: x - B > 0 and k * (x - B) + M == j * (x - B + M)
        how = (f"{first(c)} is {child} and {first(p)} is {child * k}; {M} years later they're {child + M} and "
               f"{child * k + M}. So {B} + {child} = {y}.")
        return text, fits, how


def sum_diff(y, rng):
    """Two ages add up to S and differ by D; the older one was born in B."""
    p, c = rng.choice(PARENTS)
    for _ in range(500):
        D = rng.randint(22, 60)
        young = rng.randint(4, 35)
        old = young + D
        B = y - old
        if B < 1900 or old > 95: continue
        S = old + young
        text = (f"In the mystery year, {p} and {c} have ages that add up to {S}. {first(p)} is {D} years older "
                f"and was born in {B}. What year is it?")
        fits = lambda x: x - B > D and (x - B) + (x - B - D) == S
        how = f"{first(p)} is {old} and {first(c)} is {young} ({old} + {young} = {S}). So {B} + {old} = {y}."
        return text, fits, how


def digits(y, rng):
    """Born in B; in the mystery year their age is k times the digit sum of the birth year."""
    p = rng.choice(SOLO)
    for _ in range(500):
        k = rng.choice([1, 2, 3])
        for B in rng.sample(range(1900, y), y - 1900):
            if y - B == k * sum(map(int, str(B))) and y - B >= 8: break
        else: continue
        ds = sum(map(int, str(B)))
        mult = 'equal to' if k == 1 else f'{TIMES[k]}'
        text = (f"{p} was born in {B}. In the mystery year, {first(p)}'s age is {mult} the sum of the four "
                f"digits of {first(p)}'s birth year. What year is it?")
        fits = lambda x: x - B == k * ds
        how = f"{' + '.join(str(B))} = {ds}{'' if k == 1 else f', × {k} = {k * ds}'}. So {B} + {k * ds} = {y}."
        return text, fits, how


TEMPLATES = [ratio, siblings, half, two_ratios, sum_diff, digits]


def make(y, idx):
    rng = random.Random(y * 31 + idx)
    for t in TEMPLATES[idx % len(TEMPLATES):] + TEMPLATES[:idx % len(TEMPLATES)]:
        r = t(y, rng)
        if not r: continue
        text, fits, how = r
        sols = [x for x in YEARS if fits(x)]
        assert sols == [y], (y, text, sols)
        assert str(y) not in text, (y, text)
        return text, how
    raise AssertionError(f'no age riddle for {y}')


def assign(years):
    """One riddle per round (text, worked answer); a rotating template keeps the stories varied."""
    out = [make(y, i) for i, y in enumerate(years)]
    assert len({t for t, _ in out}) == len(out)
    return out


if __name__ == '__main__':
    import sys; sys.path.insert(0, '.')
    from spec import ROUNDS
    for r, (t, h) in zip(ROUNDS, assign([r['y'] for r in ROUNDS])): print(r['y'], '|', t, '\n      ->', h)

"""Check finite LOCC policies. All comparisons use outward dyadic bounds."""
from fractions import Fraction
from functools import cache
from math import comb, isqrt
from pathlib import Path
import gzip
import sys

BITS = 184
UNIT = 1 << BITS
ORDER = 5


def check(ok, message):
    if not ok:
        raise ValueError(message)


class Box:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi):
        self.lo, self.hi = lo, hi

    def __add__(a, b):
        return Box(a.lo + b.lo, a.hi + b.hi)

    def __neg__(a):
        return Box(-a.hi, -a.lo)

    def __sub__(a, b):
        return Box(a.lo - b.hi, a.hi - b.lo)

    def __mul__(a, b):
        if a.lo >= 0 and b.lo >= 0:
            return Box(a.lo * b.lo >> BITS, -((-a.hi * b.hi) >> BITS))
        p = (a.lo * b.lo, a.lo * b.hi, a.hi * b.lo, a.hi * b.hi)
        return Box(min(p) >> BITS, -((-max(p)) >> BITS))

    def __truediv__(a, b):
        check(b.lo > 0, "denominator")
        return a * Box(UNIT**2 // b.hi, -((-UNIT**2) // b.lo))

    def sqrt(a):
        check(a.lo > 0, "square root")
        return Box(isqrt(a.lo * UNIT), isqrt(a.hi * UNIT) + 1)

    def scale(a, m):
        if m < 0:
            return Box(a.hi * m, a.lo * m)
        return Box(a.lo * m, a.hi * m)

    def __pow__(a, m):
        out = ONE
        for _ in range(m):
            out = out * a
        return out

    def floor(a):
        check(a.lo // UNIT == a.hi // UNIT, "uncertain floor")
        return a.lo // UNIT

    def contains(a, x):
        return a.lo <= x <= a.hi


def rational(x):
    q = Fraction(x) * UNIT
    return Box(q.__floor__(), q.__ceil__())


ZERO, ONE = rational(0), rational(1)
HALF = rational("0.5")
EMPTY = {(0, 0): ONE}


def combine(a, b, p):
    check(0 < p.lo <= p.hi < UNIT, "splitting probability")
    out = {k: v * p for k, v in a.items()}
    q = ONE - p
    for k, v in b.items():
        out[k] = out.get(k, ZERO) + v * q
    return out


def factor(a, y):
    """Multiply by 1 + v*y + u*y^2, retaining weighted degree <= 2*ORDER."""
    out = a.copy()
    sq = y * y
    for (i, j), val in a.items():
        deg = i + 2 * j
        if deg < 2 * ORDER:
            out[i+1, j] = out.get((i+1, j), ZERO) + val * y
        if deg + 2 <= 2 * ORDER:
            out[i, j+1] = out.get((i, j+1), ZERO) + val * sq
    return out


def burn(a, x):
    check(x.lo >= 0, "negative burn")
    out = a.copy()
    out[0, 1] = out.get((0, 1), ZERO) + x
    return out


def diagonal(masses, kappa):
    out = [ONE]
    for x in masses:
        z = x * kappa
        out.append(ZERO)
        for i in range(len(out)-1, 0, -1):
            out[i] = out[i] + z * out[i-1]
    return {(-1, k): out[k] for k in range(ORDER+1, len(out))}


def sectors(n, h, kappa):
    out = {}
    for k in range(ORDER+1):
        for j in range(k+1):
            s = ZERO
            for i in range(k+1):
                num = sum((-1)**(j-a) * comb(j, a) * comb(k-j, i-a)
                          * comb(n-j-k, k-j-i+a) for a in range(j+1)
                          if 0 <= i-a <= k-j)
                den = comb(n, k) * comb(k, i) * comb(n-k, k-i)
                w = Fraction(num * comb(2*(k-i), k-i), den)
                s = s + rational(w) * h.get((2*(k-i), i), ZERO)
            out[k, j] = s * kappa**k
    for k in range(ORDER+1, n+1):
        out[k, -1] = h.get((-1, k), ZERO) / rational(comb(n, k))
    return out


def replay(n, step, g, policy):
    check(n >= 2*ORDER and step.lo > 0 and g.lo > UNIT, "policy parameters")
    kappa = rational(n*(n-1)//2).sqrt()
    d = ONE / kappa
    C = [ZERO, d]
    used = set()
    for _ in range(max(j for _, _, _, j in policy)):
        C.append(C[-1] * g)

    @cache
    def state(l, m, i, j):
        check(l >= 0 and m >= 0 and 0 <= i <= j < len(C)
              and m + (i > 0) + (j > 0) <= n, "state")
        key = (l, m, i, j)
        if key not in policy:
            return burn({}, d.scale(m) + C[i] + C[j])
        used.add(key)
        op, mask = policy[key]
        check(mask == 0 or op in ("d", "i", "j"), "unexpected mask")
        if op == "b":
            return burn(state(l, m-1, i, j), d)
        if op == "f":
            check(i == 0, "chunk conversion")
            return state(l, m-1, min(1, j), max(1, j))
        if op in ("v", "w", "I", "J"):
            a, b = (i, j) if op in ("v", "I") else (j, i)
            check(a > 0, "missing chunk")
            lo = state(l, m, 0, b)
            if op in ("I", "J"):
                return burn(lo, C[a])
            hi = state(l, m, min(a+1, b), max(a+1, b))
            return combine(hi, lo, ONE / g)

        if op == "d":
            x, m = d, m-1
        elif op == "i":
            x, i = C[i], 0
        elif op == "j":
            x, i, j = C[j], 0, i
        else:
            raise ValueError("unknown action")
        k = ONE + step.scale(l)
        need = k - C[i] - C[j]
        count = (need / d).floor()
        small = need - d.scale(count)
        check(x.lo > 0 and 0 <= count < m and small.lo > 0
              and small.hi < d.lo, "launch")
        seq = [small] + [d]*count
        if i:
            seq.append(C[i])
        if j:
            seq.append(C[j])
        check(0 <= mask < 1 << (len(seq)-1), "pair mask")

        def plain(s, seq):
            if not seq:
                return EMPTY
            c, *rest = seq
            y = c / s
            ok = factor(plain(s + y, rest), y)
            bad = factor(burn({}, sum(rest, ZERO)), -s)
            return combine(ok, bad, s / (s + y))

        def path(s, q, r):
            if r == len(seq):
                return EMPTY
            c = seq[r]
            y = c / s
            ok = factor(path(s+y, q+c, r+1), y)
            if not (mask >> r) & 1:
                k1 = k + s*s - q
                L = -((ONE - k1) / step).floor()
                check(L > l, "level")
                ratio = k1 / (ONE + step.scale(L))
                check(0 < ratio.lo <= ratio.hi < UNIT, "rescale")
                rest = seq[r+1:]
                a = i if len(rest) > 1 else 0
                b = j if rest else 0
                tail = state(L, len(rest)-(a > 0)-(b > 0), a, b)
                scaled = {(v, u): z * ratio**(v//2 + u)
                          for (v, u), z in tail.items()}
                bad = factor(burn(scaled, (ONE-ratio)*sum(rest, ZERO)), -s)
                return combine(ok, bad, s / (s+y))

            f = seq[-1]
            rest = seq[r+1:-1]
            h = (c + f.scale(2)) / s
            u = h * HALF
            a = u + (u*u + f).sqrt()
            b = -f / a
            good = factor(factor(plain(s+h, rest), a), b)
            terminal = burn({}, sum(rest, ZERO))

            def branch(z):
                bad = factor(factor(terminal, z), -s-z)
                return combine(good, bad, (s*HALF+z)/(s+h))

            weak = combine(branch(a), branch(b), -b/(a-b))
            return combine(ok, weak, s / (s + y.scale(2)))

        start = x.sqrt()
        result = factor(path(start, ZERO, 0), start)
        result = burn({k: v for k, v in result.items() if k[0] % 2 == 0},
                      d.scale(m) - need)
        if l == 0:
            result.update(diagonal([x] + seq, kappa))
        return result

    h = state(0, n, 0, 0)
    check(len(used) == len(policy), "unreachable policy entries")
    state.cache_clear()
    vals = sectors(n, h, kappa)
    check(vals[1, 0].contains(UNIT), "target normalization")
    check((vals[2, 0]-vals[0, 0]).contains(0), "k=2")
    check((vals[1, 1]+vals[0, 0]*d.scale(n)).contains(UNIT), "k=1")
    return vals


def load(path):
    raw = gzip.decompress(path.read_bytes()) if path.suffix == ".gz" else path.read_bytes()
    first, *blocks = raw.decode("ascii").split("policy ")
    check(not first and len(blocks) == 2, "two policies")
    params = []
    for block in blocks:
        head, *lines = block.splitlines()
        n, step, g, _ = head.split()
        table = {}
        for line in lines:
            l, m, i, j, run = line.split()
            l, m, i, j = map(int, (l, m, i, j))
            pos = 0
            while pos < len(run):
                op = run[pos]
                pos += 1
                if op != ".":
                    check(op in "bfIJvwdij", "action")
                    start = pos
                    while pos < len(run) and run[pos].isdigit():
                        pos += 1
                    mask = int(run[start:pos] or "0")
                    key = (l, m, i, j)
                    check(key not in table, "duplicate entry")
                    table[key] = op, mask
                j += 1
        params.append((int(n), rational(step), rational(g), table))
    check(params[0][0] == params[1][0], "size")
    return params


def certify(path, expected=None):
    policies = load(path)
    n = policies[0][0]
    check(expected in (None, n), "wrong policy file size")
    a, b = [replay(*p) for p in policies]
    x = a[2, 2] - a[2, 1]
    y = b[2, 1] - b[2, 2]
    check(x.lo > 0 and y.lo > 0, f"opposite signs at n={n}")
    t = y / (x + y)
    vals = combine(a, b, t)
    A = vals[0, 0]
    beta = ONE / (ONE + rational(Fraction(2*n, n-1)).sqrt())
    check((vals[2, 1]-A).contains(0) and (vals[2, 2]-A).contains(0), "sum rule")
    slack = (A-beta).lo
    margin = min((A-v).lo for (k, j), v in vals.items() if k >= 3)
    check(slack > 0 and margin > 0, f"slack and margin at n={n}")
    print(n, sum(len(p[3]) for p in policies),
          *(v * 10**8 // UNIT for v in (t.lo, A.lo, slack, margin)))


if __name__ == "__main__":
    print("n states t vacuum excess margin (last four in units 1e-8)")
    if len(sys.argv) > 1:
        for arg in sys.argv[1:]:
            certify(Path(arg))
    else:
        directory = Path(__file__).with_name("policies")
        for size in range(13, 43):
            certify(directory / f"{size}.txt.gz", size)

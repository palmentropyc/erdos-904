"""Tests with explicit graphs.
1. Graphs of the types (E), (O1), (O2), (O3) of Theorem 1 for n up to 40: number of edges floor(F(N)/2) and largest degree sum N of an
   r-clique. Control: the same graphs with one edge moved from a full class to the remaining vertices must have a larger value.
2. The graphs G_w of section 5 of PROOF.md, with the same roundings as there: the two displayed bounds, and Theorem 2(a).
3. Theorem 2(b) for given n, r, m, in exact arithmetic (n up to 10^6), with the value of w that the proof chooses. Control: 7n for 8n.
Exits non-zero on failure; no assert."""
import signal
import sys
from fractions import Fraction as Fr
from math import floor, sqrt

signal.alarm(900)  # time limit in seconds: the process is ended with a non-zero exit code


def fail(msg):
    print("FAILED", msg)
    sys.exit(1)


def turan(n, r):
    rho = n % r
    return ((r - 1) * (n * n - rho * rho) // r + rho * (rho - 1)) // 2


def value(n, r, m):
    """exact value of D_r(n,m) for m >= t_r(n) (ToskElCalcetin, 2026)"""
    if 2 * m == n * (n - 1):
        return r * (n - 1)
    q = 2 * m // n
    return r * q + min(r, -(-(2 * m - q * n) // (n - q - 1)))


def heaviest(adj, r):
    """largest degree sum of an r-clique, by branch and bound over vertices of decreasing degree"""
    n = len(adj)
    order = sorted(range(n), key=lambda v: -len(adj[v]))
    deg = [len(adj[v]) for v in order]
    pos = {v: i for i, v in enumerate(order)}
    later = [sum(1 << pos[w] for w in adj[v] if pos[w] > pos[v]) for v in order]
    best = 0

    def rec(cand, left, total):
        nonlocal best
        if left == 0:
            best = max(best, total)
            return
        while cand:
            v = (cand & -cand).bit_length() - 1
            if total + left * deg[v] <= best:
                return
            cand &= cand - 1
            rec(cand & later[v], left - 1, total + deg[v])
    rec((1 << n) - 1, r, 0)
    return best


def realise(degrees):
    """edges of a graph with the given degrees (Havel-Hakimi), or None"""
    left, edges = dict(degrees), []
    while left:
        v = max(left, key=lambda u: (left[u], u))
        d = left.pop(v)
        for w in sorted(left, key=lambda u: (-left[u], u))[:d]:
            if left[w] == 0:
                return None
            left[w] -= 1
            edges.append((v, w))
            d -= 1
        if d:
            return None
    return edges


def build(n, q, s, kind):
    """graph of type kind, given by its complement; None if the rest cannot be realised"""
    k = n - q - 1
    co, start = [], 0

    def clique(size):
        nonlocal start
        block = range(start, start + size)
        co.extend((a, b) for a in block for b in block if a < b)
        start += size
        return block
    if kind == "O2":
        for _ in range(s - 1):
            clique(k)
        C = clique(k - 1)
        rest = range(start, n)
        need = {v: k for v in rest}
        for i, v in enumerate(C):
            co.append((v, rest[i % len(rest)]))
            need[rest[i % len(rest)]] -= 1
    else:
        if kind == "O3":
            for _ in range(s - 2):
                clique(k)
            co.extend((start + i, start + (i + 1) % 5) for i in range(5))
            start += 5
        else:
            for _ in range(s):
                clique(k)
        need = {v: k for v in range(start, n)}
        if kind == "O1":
            need[n - 1] += 1
    if min(need.values()) < 0:
        return None
    more = realise(need)
    if more is None:
        return None
    adj = [set(range(n)) - {v} for v in range(n)]
    for a, b in co + more:
        adj[a].discard(b)
        adj[b].discard(a)
    return adj


count, controls = dict.fromkeys(("E", "O1", "O2", "O3"), 0), 0
for n, rs in [(n, range(2, n + 1)) for n in range(3, 13)] + [(n, (2, 3, 4, 5)) for n in (13, 14, 15, 17, 18, 21, 24, 30, 31, 40)]:
    for r in rs:
        for q in range(n - 1):
            for s in range(r):
                N, k = r * q + s, n - q - 1
                F = q * n + s * k
                if N < (r - 1) * n or value(n, r, F // 2) != N:
                    continue
                for kind in ("O1", "O2", "O3") if F % 2 else ("E",):
                    if (kind == "O2" and s < 1) or (kind == "O3" and (s < 2 or k != 3)):
                        continue
                    adj = build(n, q, s, kind)
                    if adj is None:
                        if kind in ("E", "O1"):
                            fail(f"no graph of type {kind} for n={n} r={r} N={N}")
                        continue
                    if sum(map(len, adj)) // 2 != F // 2 or heaviest(adj, r) != N:
                        fail(f"type {kind} n={n} r={r} N={N}: {sum(map(len, adj)) // 2} edges, value {heaviest(adj, r)}")
                    count[kind] += 1
                    if kind == "E" and 1 <= s and k >= 2 and r >= 3 and k < n - s * k:
                        # join two vertices of the first class and separate two adjacent vertices of the rest
                        rest = range(s * k, n)
                        pair = next(((a, b) for a in rest for b in rest if a < b and b in adj[a]), None)
                        if pair:
                            adj[0].add(1), adj[1].add(0), adj[pair[0]].remove(pair[1]), adj[pair[1]].remove(pair[0])
                            if heaviest(adj, r) <= N:
                                fail(f"control accepted n={n} r={r} N={N}")
                            controls += 1
if min(count.values()) < 5 or controls < 20:
    fail(f"too few cases {count} {controls}")
print(f"part 1: graphs of the types {count} have the predicted number of edges and value; {controls} changed graphs have a larger value (control)")


def g_w(n, r, w):
    """the graph G_w of section 5"""
    l = floor((1 + w) * n / r)
    k = n - (r - 2) * l
    h, d = k // 2, floor(Fr(k, 2) - w * n)
    if not 0 <= d <= h:
        fail("degree in G_w")
    base = (r - 2) * l
    cls = [v // l if v < base else r - 2 for v in range(n)]
    adj = [{u for u in range(n) if cls[u] != cls[v]} for v in range(n)]
    for i in range(h):
        for j in range(d):
            a, b = base + i, base + h + (i + j) % h
            adj[a].add(b)
            adj[b].add(a)
    return adj


rows = smaller = 0
for r, sizes in ((3, (120, 240)), (4, (97, 160)), (5, (61, 100)), (6, (60,))):
    for n in sizes:
        for i in range(1, 11):
            w = Fr(2 * i, 10 * (3 * r - 2))
            adj = g_w(n, r, w)
            m, top = sum(map(len, adj)) // 2, heaviest(adj, r)
            g = 2 * w - (r - 2) * w * w / 2
            if top > (r - 1 - 2 * w) * n + 2 * (r - 2) or 2 * r * m < (r - 1 - g) * n * n - 2 * r * (r - 1) * n:
                fail(f"bounds of section 5, r={r} n={n} w={w}")
            if not (r - 2) * n * n < 2 * (r - 1) * m <= 2 * (r - 1) * turan(n, r):
                continue  # outside the range of Theorem 2
            x, loss = (r - 1) * n - 2 * r * m / n, 2 * r * m / n - top
            Z = 2 * n / (r - 1) * (1 - sqrt(1 - (r - 1) * x / n))
            if loss > (r - 1) * Z * Z / (4 * n) + 1e-9:
                fail(f"Theorem 2(a), r={r} n={n} w={w}")
            if abs(loss - (r - 2) * x * x / (8 * n)) > 3 * r:
                fail(f"size of the loss, r={r} n={n} w={w}")
            rows += 1
            smaller += loss > 0
            if i == 7:
                print(f"part 2: r={r} n={n} m={m}: value {top}, 2rm/n = {2 * r * m / n:.1f}, loss {loss:.1f}, (r-2)x^2/8n = {(r - 2) * x * x / (8 * n):.1f}, bound (a) {(r - 1) * Z * Z / (4 * n):.1f}")
if rows < 40 or smaller < 20:
    fail(f"too few graphs in part 2: {rows} {smaller}")
print(f"part 2: {rows} graphs G_w satisfy the bounds; {smaller} of them have no r-clique with degree sum 2rm/n (control: the bound for m >= t_r(n) fails)")


def lower_bound_b(n, r, m, eight=8):
    """Theorem 2(b) for given n, r, m, exact: the graph G_w of the proof has at least m edges, and the
    largest degree sum of its r-cliques is at most 2rm/n - (r-2)x^2/(8n) + 3r^2"""
    x, c = Fr((r - 1) * n * n - 2 * r * m, n), 2 * r * (r - 1)
    right = Fr(2 * r * m, n) - (r - 2) * x * x / (eight * n) + 3 * r * r
    if x <= c:
        return (r - 1) * n <= right  # the Turan graph
    y = (x - c) / n
    w = Fr(floor((2 - sqrt(4 - 2 * (r - 2) * y)) / (r - 2) * 10**12) - 2, 10**12)  # g(w) <= y, rounded down
    if not (0 <= w <= Fr(2, 3 * r - 2) and 2 * w - (r - 2) * w * w / 2 <= y):
        fail(f"w for r={r} n={n} m={m}")
    l = floor((1 + w) * n / r)
    k = n - (r - 2) * l
    h, d = k // 2, floor(Fr(k, 2) - w * n)
    edges = ((r - 2) * l * (n - l) + k * (n - k)) // 2 + h * d
    return 0 <= d <= h and edges >= m and (r - 2) * (n - l) + 2 * (n - k + d) <= right


cases = wrong = 0
for r in range(3, 13):
    for n in (r, r + 1, 2 * r + 1, 50, 101, 1000, 4999, 100003, 10**6):
        low, high = (r - 2) * n * n // (2 * (r - 1)) + 1, turan(n, r)
        for i in range(41):
            m = low + (high - low) * i // 40
            if not low <= m <= high or n < r:
                continue
            cases += 1
            if not lower_bound_b(n, r, m):
                fail(f"Theorem 2(b), r={r} n={n} m={m}")
            wrong += not lower_bound_b(n, r, m, 7)
if cases < 2000 or wrong < 20:
    fail(f"part 3: {cases} {wrong}")
print(f"part 3: Theorem 2(b) holds for {cases} triples (n,m,r) with n <= 10^6, r <= 12; with 7n for 8n the graphs G_w do not give it in {wrong} cases (control)")
print("OK constructions")

"""Occurrence multiplicities of Cayley patterns one letter below the host."""
from collections import Counter
from itertools import product


def words(n):
    for k in range(1, n + 1):
        for w in product(range(1, k + 1), repeat=n):
            if len(set(w)) == k:
                yield w


def pack(w):
    rank = {v: i for i, v in enumerate(sorted(set(w)), 1)}
    return tuple(rank[v] for v in w)


def profile(p, k):
    m, r = len(p), max(p)
    values = Counter(p)
    windows = Counter()
    if k in (r, r + 1):
        windows[1] = k * (m + 1)
        for i in range(m):
            for j in range(i + 1, m + 1):
                block = p[i:j]
                if k == r:
                    windows[len(block) + 1] += int(len(set(block)) == 1)
                elif all(values[a] == 1 for a in block):
                    for step in (-1, 1):
                        windows[len(block) + 1] += int(all(
                            b - a == step for a, b in zip(block, block[1:])))
    return [windows[d] - 2 * windows[d + 1] + windows[d + 2]
            for d in range(1, m + 2)]


def maximal_blocks(p, k):
    """Count maximal blocks by length, scanning each direction separately."""
    freq = Counter(p)
    lengths = Counter()
    for step in ((0,) if k == max(p) else (-1, 1)):
        size = 0
        for i, value in enumerate(p):
            eligible = step == 0 or freq[value] == 1
            if size and (not eligible or value - p[i-1] != step):
                lengths[size] += 1
                size = 0
            size += int(eligible)
        if size:
            lengths[size] += 1
    return [lengths[j] for j in range(1, len(p)+1)]


def test(m):
    totals, counts = Counter(), Counter()
    for w in words(m + 1):
        k = max(w)
        totals[k] += 1
        mult = Counter(pack(w[:i] + w[i+1:]) for i in range(m + 1))
        for p, d in mult.items():
            counts[p, k, d] += 1
    number = 0
    for p in words(m):
        number += 1
        avoided = []
        for k in sorted(totals):
            obs = [counts[p, k, d] for d in range(1, m + 2)]
            if obs != profile(p, k):
                raise ValueError((p, k, obs))
            if k in (max(p), max(p)+1) and obs[1:] != maximal_blocks(p, k):
                raise ValueError(('maximal blocks', p, k, obs))
            avoided.append(totals[k] - sum(obs))
        r = max(p)
        singles = list(Counter(p).values()).count(1)
        if sum(totals.values()) - sum(avoided) != 2*r*(m+1)+1-2*singles:
            raise ValueError(p)
        if p in ((1,1,2,2), (1,1,1,2), (1,2,1,2)):
            print(''.join(map(str,p)), 'avoidance', avoided, sum(avoided),
                  'multiplicities at maximum 2', profile(p,2))
    print(f'm={m}, patterns={number}, hosts={sum(totals.values())}, profiles and maximal blocks agree')


for m in range(1, 7):
    test(m)

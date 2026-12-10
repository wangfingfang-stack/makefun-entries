"""Shortest-path solver: one Dijkstra per distinct query source.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out
(standard input is closed and standard output is not read).

Method
------
- Queries are grouped by source, so a source shared by many queries is
  searched once; each search stops as soon as every target asked from
  that source is settled. Unreached targets keep -1.
- Distances are exact Python ints throughout (path totals can pass
  2^53), never floats; INF = 2**62 is above any possible path.
- Two shortest-path engines, picked by the largest edge weight C:
  Dial's algorithm with C+1 circular buckets when C <= 16 (all queued
  distances stay within [cur, cur+C], so C+1 buckets suffice), else a
  binary heap (heapq). Both settle nodes in increasing distance order
  and skip stale entries via the dist[] check.
- Fast I/O: the whole file is parsed with map(int, data.split()), the
  adjacency is built from C-level slices, answers are joined once.

Bug found in testing, fixed
---------------------------
An early s == t shortcut double-decremented the pending-target counter:
the search stopped one target early and left that answer at -1. Fixed
by removing the shortcut entirely; s == t is now answered by the
normal search (distance 0 when the source is settled).

Local verification
------------------
- Kit examples: 4/4 byte-identical against the reference outputs
  (ex1-brief, ex2-edges, ex3-single, p1-practice).
- 12 generated stress cases pass (no-edges, single-node, tiny
  exhaustive, random sparse, long chain with 10^11-10^12 weights,
  wide fan-out, 50k repeated query pairs, 0/1/2 ties, road grid,
  291 small-source components, mixed graph, big zero-weight cycle).
- 18 Dial fuzz cases pass (max weight C = 0, 1, 2, 5, 16 via Dial;
  C = 17 via heapq), including zero cycles and s == t queries.
- No-edges case runs in ~0.036 s wall, against the 0.6 s cap.
"""

import os
from heapq import heappop, heappush

INF = 1 << 62
DIAL_MAX_C = 16


def main():
    name = None
    for f in os.listdir("/input"):
        if f.endswith(".in"):
            name = f
            break
    with open(os.path.join("/input", name), "rb") as fh:
        data = fh.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    us = nums[3:3 + 3 * m:3]
    vs = nums[4:3 + 3 * m:3]
    ws = nums[5:3 + 3 * m:3]
    for u, v, w in zip(us, vs, ws):
        adj[u].append((v, w))
    maxw = max(ws) if ws else 0

    p = 3 + 3 * m
    by_src = {}
    for qi in range(q):
        s = nums[p]
        t = nums[p + 1]
        p += 2
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [qi]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [qi]
            else:
                lst.append(qi)

    ans = [-1] * q
    hpop = heappop
    hpush = heappush
    istgt = bytearray(n)
    use_dial = maxw <= DIAL_MAX_C

    for s, tgt in by_src.items():
        for t in tgt:
            istgt[t] = 1
        pending = len(tgt)
        dist = [INF] * n
        dist[s] = 0
        if use_dial:
            B = maxw + 1
            buckets = [[] for _ in range(B)]
            buckets[0].append(s)
            total = 1
            cur = 0
            while total and pending:
                b = buckets[cur % B]
                while b and pending:
                    u = b.pop()
                    total -= 1
                    if dist[u] != cur:
                        continue
                    if istgt[u]:
                        for qi in tgt[u]:
                            ans[qi] = cur
                        pending -= 1
                        if pending == 0:
                            break
                    au = adj[u]
                    for v, w in au:
                        nd = cur + w
                        if nd < dist[v]:
                            dist[v] = nd
                            buckets[nd % B].append(v)
                            total += 1
                if not total or not pending:
                    break
                for k in range(1, B):
                    if buckets[(cur + k) % B]:
                        cur += k
                        break
                else:
                    break
        else:
            heap = [(0, s)]
            while heap:
                d, u = hpop(heap)
                if d != dist[u]:
                    continue
                if istgt[u]:
                    for qi in tgt[u]:
                        ans[qi] = d
                    pending -= 1
                    if pending == 0:
                        break
                au = adj[u]
                for v, w in au:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        hpush(heap, (nd, v))
        for t in tgt:
            istgt[t] = 0

    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(map(str, ans)) + "\n")


if __name__ == "__main__":
    main()

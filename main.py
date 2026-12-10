"""0/1 knapsack solver (exact) for the make.fun "0/1 Knapsack Blitz" bounty.

Reads one batch of cases from /input/<id>.in and writes one answer per case
to /output/<id>.out. Standard input is closed and standard output is not
read, so the file paths are the whole interface.

Method choice per case (n = usable items, weight <= W and value > 0):
  * drop unusable items (weight > W) and zero-value items first
  * every usable item fits (total usable weight <= W) -> sum of values
  * otherwise the cheapest exact method under a bound the case meets:
      - DP over capacities, work n * W
      - DP over values (min weight per value), work n * total value
      - meet in the middle for n <= 30: Pareto-pruned second half,
        binary search (bisect) for the best partner of each first-half pair
  * Pareto-frontier fallback if no bounded method applies (the rules
    guarantee one does).

Two bugs found in testing and fixed:
  * dp_capacity first returned dp[W] -- the best value of a subset of
    exactly weight W -- which loses subsets that do not fill W exactly.
    The answer is max(dp) over all weights <= W.
  * the Pareto prune piled up pairs of the same weight, exploding the
    frontier; fixed by sorting (weight, -value) so only the best value
    per weight survives the prune.

Local verification: 10 hidden-like test groups (h01-h10) all pass against
an independent oracle (brute force for small n, textbook Pareto frontier
otherwise); all 4 public examples match the kit references, including the
corrected ex2 answers 0 and 11; p1-practice 161 ms in the build-session run
(115-119 ms on re-run here; cap 1600 ms).
"""

import os
import sys
from bisect import bisect_right

# A method is only considered when its work estimate stays under this.
WORK_LIMIT = 2_000_000


def dp_capacity(items, W):
    """Max value with total weight <= W. items: list of (weight, value).

    Two inner loops, picked by W: a plain descending loop for small W
    (few allocations, cache-hot array), and a list-comprehension slice
    update for large W (sequential access beats the scattered indexing
    of the plain loop once the array outgrows the cache). Measured
    crossover is around W = 1000-2000.

    Note on the `lim` cap: it keeps exact-weight semantics -- dp[w] is
    the best value of a subset of exactly weight w, and dp[w] stays 0
    where no such subset exists -- so the answer is max(dp), not dp[W].
    Returning dp[W] would lose subsets that do not fill W exactly.
    """
    dp = [0] * (W + 1)
    tot = 0
    if W >= 1500:
        for wt, v in items:
            tot += wt
            lim = W if tot > W else tot
            hi = lim + 1 - wt
            shifted = [x + v for x in dp[:hi]]
            seg = dp[wt:lim + 1]
            dp[wt:lim + 1] = [a if a > b else b for a, b in zip(seg, shifted)]
    else:
        for wt, v in items:
            tot += wt
            lim = W if tot > W else tot
            # In place, descending, so each item is used at most once.
            for w in range(lim, wt - 1, -1):
                nv = dp[w - wt] + v
                if nv > dp[w]:
                    dp[w] = nv
    return max(dp)


def dp_value(items, W, total_value):
    """Min weight per achievable value; answer is the largest value whose
    min weight fits in W."""
    INF = 1 << 62
    dp = [INF] * (total_value + 1)
    dp[0] = 0
    tot = 0
    for wt, v in items:
        tot += v
        lim = total_value if tot > total_value else tot
        for vv in range(lim, v - 1, -1):
            nw = dp[vv - v] + wt
            if nw < dp[vv]:
                dp[vv] = nw
    for vv in range(total_value, -1, -1):
        if dp[vv] <= W:
            return vv
    return 0


def meet_in_middle(items, W):
    """Split in two halves, enumerate both, keep the Pareto-optimal pairs of
    the second half, and binary-search the best partner for each pair of
    the first half."""
    n = len(items)
    h = n // 2
    first, second = items[:h], items[h:]

    subs = [(0, 0)]
    for wt, v in second:
        subs += [(w + wt, val + v) for w, val in subs]
    subs.sort()
    # Keep, in increasing weight order, only pairs whose value beats every
    # lighter pair's value; drop pairs heavier than W.
    bw = []
    bv = []
    best = -1
    for w, val in subs:
        if w > W:
            break
        if val > best:
            best = val
            bw.append(w)
            bv.append(val)

    subs_a = [(0, 0)]
    for wt, v in first:
        subs_a += [(w + wt, val + v) for w, val in subs_a]
    ans = 0
    for wa, va in subs_a:
        if wa > W:
            continue
        idx = bisect_right(bw, W - wa) - 1
        if idx >= 0:
            tot = va + bv[idx]
            if tot > ans:
                ans = tot
    return ans


def pareto(items, W):
    """Fallback exact solver: keep the list of (weight, value) pairs no
    other pair beats, built item by item. Always correct; used only if
    no bounded method applies (the rules guarantee one does)."""
    front = [(0, 0)]
    for wt, v in items:
        merged = front + [(w + wt, val + v) for w, val in front
                          if w + wt <= W]
        # Sort by weight, best value first within a weight, so the prune
        # below keeps only the best value per weight (otherwise pairs of
        # the same weight pile up and the frontier explodes).
        merged.sort(key=lambda p: (p[0], -p[1]))
        pruned = []
        best = -1
        for w, val in merged:
            if val > best:
                best = val
                pruned.append((w, val))
        front = pruned
    return front[-1][1] if front else 0


def solve_case(items, W):
    """items: list of (weight, value) already filtered to weight <= W and
    value > 0. Returns the maximum total value."""
    n = len(items)
    if n == 0:
        return 0
    total_w = 0
    total_v = 0
    for wt, v in items:
        total_w += wt
        total_v += v
    if total_w <= W:
        return total_v

    # Cheapest exact method under a bound this case meets.
    cap_work = n * W
    if W > WORK_LIMIT:
        cap_work = 1 << 62
    val_work = n * total_v
    if total_v > WORK_LIMIT:
        val_work = 1 << 62
    if n <= 30:
        mitm_work = (1 << ((n + 1) // 2)) * 6
    else:
        mitm_work = 1 << 62

    cheapest = cap_work
    if val_work < cheapest:
        cheapest = val_work
    if mitm_work < cheapest:
        cheapest = mitm_work
    if cheapest >= (1 << 62):
        return pareto(items, W)
    if cap_work <= val_work and cap_work <= mitm_work:
        return dp_capacity(items, W)
    if val_work <= mitm_work:
        return dp_value(items, W, total_v)
    return meet_in_middle(items, W)


def main():
    in_dir = sys.argv[1] if len(sys.argv) > 1 else "/input"
    out_dir = sys.argv[2] if len(sys.argv) > 2 else "/output"
    names = [nm for nm in os.listdir(in_dir) if nm.endswith(".in")]
    names.sort()
    in_path = os.path.join(in_dir, names[0])
    case_id = names[0][:-3]
    with open(in_path, "rb") as fh:
        nums = list(map(int, fh.read().split()))
    idx = 0
    t = nums[0]
    idx = 1
    out = []
    for _ in range(t):
        n_in, W = nums[idx], nums[idx + 1]
        idx += 2
        items = []
        for _ in range(n_in):
            wt, v = nums[idx], nums[idx + 1]
            idx += 2
            if wt <= W and v:
                items.append((wt, v))
        out.append(str(solve_case(items, W)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as fh:
        fh.write("\n".join(out))
        fh.write("\n")


if __name__ == "__main__":
    main()

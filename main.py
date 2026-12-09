# SPDX-License-Identifier: MIT
"""Fastest single-source shortest-path solver (Dijkstra, exact integers).

Contract: reads the single case file in /input/<id>.in, writes Q answer
lines to /output/<id>.out. Standard input/output are not used.

Speed design (rank is by CPU time):
  * one read + split, ints parsed by C-level map(int, ...)
  * parallel edges are left as-is: a separate dedupe pass was measured
    slower than the heap work it saves on every test shape
  * queries grouped by source; repeated (s, t) pairs answered once
  * s == t answered 0 without any search
  * Dijkstra once per distinct source, stopping the moment every target
    of that source is settled
  * distance stored in one array allocated ONCE, INF = unvisited, with a
    `touched` list so each run's nodes reset in O(reach) -- no fresh O(N)
    list per source (the many-sources test has 291 sources -- fresh lists
    per source are the known slow path), and one comparison per relaxation
  * exact Python ints throughout; never floats (totals pass 2**53)
"""

import os
from heapq import heappush, heappop


def main():
    names = os.listdir("/input")
    name = names[0]
    for nm in names:
        if nm.endswith(".in"):
            name = nm
            break
    case_id = name[:-3] if name.endswith(".in") else name

    with open("/input/" + name, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # --- edges: adjacency lists, built directly (measured: a separate
    # dedupe pass costs more in dict/divmod work than it saves in heap
    # work on every test shape, including parallel-heavy small graphs) ---
    i = 3
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = nums[i]
        v = nums[i + 1]
        w = nums[i + 2]
        i += 3
        adj[u].append((v, w))

    # --- queries grouped by source, then by target (lists: append is O(1);
    # tuple concat would be quadratic on the repeated-pairs test) ---
    ans = [-1] * q
    by_src = {}
    for qi in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [qi]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [qi]
            else:
                lst.append(qi)
    del nums

    # --- one Dijkstra per distinct source, early stop ---
    # dist holds INF for unvisited nodes; `touched` lists every node whose
    # dist was set this run so it can be reset to INF afterwards. One
    # comparison per relaxation (nd < dist[v]), no separate stamp array.
    INF = 1 << 62
    dist = [INF] * n
    push = heappush
    pop = heappop

    for s, tmap in by_src.items():
        self_qs = tmap.pop(s, None)
        if self_qs is not None:
            for qi in self_qs:
                ans[qi] = 0
        if not tmap:
            continue
        dist[s] = 0
        touched = [s]
        heap = [(0, s)]
        while heap:
            du, u = pop(heap)
            if du != dist[u]:
                continue
            lst = tmap.get(u)
            if lst is not None:
                for qi in lst:
                    ans[qi] = du
                del tmap[u]
                if not tmap:
                    break
            au = adj[u]
            for v, w in au:
                nd = du + w
                dv = dist[v]
                if nd < dv:
                    if dv == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for v in touched:
            dist[v] = INF

    os.makedirs("/output", exist_ok=True)
    with open("/output/" + case_id + ".out", "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


main()

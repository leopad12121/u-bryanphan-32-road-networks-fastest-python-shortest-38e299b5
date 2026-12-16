import os
import sys
from heapq import heappop, heappush


def _dijkstra(n, starts, vs, ws, hubs):
    """Multi-source Dijkstra over a CSR graph; returns (reached, dist_sum)."""
    dist = [-1] * n
    heap = []
    for h in hubs:
        if dist[h] < 0:
            dist[h] = 0
            heap.append((0, h))
    # Every key is 0, so the list is already a valid heap.
    total = 0
    reached = 0
    pop = heappop
    push = heappush
    while heap:
        d, u = pop(heap)
        if d != dist[u]:
            continue
        reached += 1
        total += d
        for i in range(starts[u], starts[u + 1]):
            v = vs[i]
            nd = d + ws[i]
            dv = dist[v]
            if dv < 0 or nd < dv:
                dist[v] = nd
                push(heap, (nd, v))
    return reached, total


def _solve_pure(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    out = []
    pos = 1
    for _ in range(nums[0]):
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        end = pos + 3 * m
        while pos < end:
            adj[nums[pos]].append((nums[pos + 1], nums[pos + 2]))
            pos += 3
        # Flatten adjacency into CSR arrays for the shared Dijkstra loop.
        starts = [0] * (n + 1)
        vs = []
        ws = []
        for i, edges in enumerate(adj):
            for v, w in edges:
                vs.append(v)
                ws.append(w)
            starts[i + 1] = len(vs)
        reached, total = _dijkstra(n, starts, vs, ws, hubs)
        out.append(f"{reached} {total}")
    return "\n".join(out) + "\n"


def _solve_numpy(data):
    import numpy as np

    a = np.fromstring(data, dtype=np.int64, sep=" ")
    if a.size == 0:
        return ""
    out = []
    pos = 1
    for _ in range(int(a[0])):
        n, m, s = int(a[pos]), int(a[pos + 1]), int(a[pos + 2])
        pos += 3
        hubs = a[pos:pos + s].tolist()
        pos += s
        e = a[pos:pos + 3 * m].reshape(m, 3)
        pos += 3 * m
        order = np.argsort(e[:, 0], kind="stable")
        es = e[order]
        counts = np.bincount(e[:, 0], minlength=n)
        starts = np.zeros(n + 1, dtype=np.int64)
        np.cumsum(counts, out=starts[1:])
        reached, total = _dijkstra(
            n, starts.tolist(), es[:, 1].tolist(), es[:, 2].tolist(), hubs
        )
        out.append(f"{reached} {total}")
    return "\n".join(out) + "\n"


def solve(data):
    """data: bytes. Returns one 'reachable sum' line per map."""
    # numpy's parser and CSR build win big on large inputs, but its import
    # cost would dominate small ones, so route by size and fall back to
    # pure Python if numpy is unavailable.
    if len(data) > 200_000:
        try:
            return _solve_numpy(data)
        except ImportError:
            pass
    return _solve_pure(data)


def main():
    if os.path.isdir("/input"):
        files = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
    else:
        files = []
    if files:
        os.makedirs("/output", exist_ok=True)
        for f in files:
            with open("/input/" + f, "rb") as fh:
                result = solve(fh.read())
            with open("/output/" + f[:-3] + ".out", "w") as fh:
                fh.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()

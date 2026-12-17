import os
import sys
from heapq import heappop, heappush


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 1
    out = []
    for _ in range(nums[0]):
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        end = pos + 3 * m
        adj = [[] for _ in range(n)]
        # Pack each road as (v << 20) | w (w <= 10^6 < 2^20): one int
        # per edge keeps building and relaxing cheap.
        for u, v, w in zip(nums[pos:end:3], nums[pos + 1:end:3], nums[pos + 2:end:3]):
            adj[u].append((v << 20) | w)
        pos = end
        INF = 1 << 62
        dist = [INF] * n
        heap = []
        for h in dict.fromkeys(hubs):  # revision: skip duplicate hubs
            if dist[h]:
                dist[h] = 0
                heap.append((0, h))
        heap.sort()
        settled = 0
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            settled += 1
            if settled == n:
                break
            for packed in adj[u]:
                v = packed >> 20
                nd = d + (packed & 1048575)
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))
        total = 0
        reachable = 0
        for d in dist:
            if d != INF:
                reachable += 1
                total += d
        out.append(f"{reachable} {total}")
    return "\n".join(out) + "\n"


def main():
    # Grader: single file in /input, answer to /output/<id>.out.
    # Local sample: stdin -> stdout.
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        with open(os.path.join("/input", name), "rb") as fh:
            data = fh.read()
        stem = name[:-3] if name.endswith(".in") else name
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", stem + ".out"), "w", encoding="utf-8") as fh:
            fh.write(solve(data))
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()

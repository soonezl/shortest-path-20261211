# Shortest Path Blitz: Fastest Solver Wins
# Single-source shortest path queries on a large sparse directed graph.
#
# Input (one case): N M Q, then M lines "u v w" (directed edge u -> v,
# weight w, 0 <= w <= 10^12), then Q lines "s t" (query). Nodes are
# numbered 0..N-1. Output: one line per query, the least total weight
# from s to t, or -1 when unreachable. Answers are exact integers
# (they can pass 2**53), so no floats anywhere.
#
# Method: Dijkstra (binary heap) once per DISTINCT source, with the
# queries grouped by source. Each run stops as soon as every distinct
# target asked from that source has been settled (popped from the heap,
# which is when its distance becomes final). Distances live in
# versioned arrays so a new source never pays for a fresh [INF]*N list.
#
# File contract (the brief's trap): in grading, stdin is closed and
# stdout is not read. The program reads /input/<id>.in (or
# $MAKEFUN_INPUT_DIR) and writes /output/<id>.out (or
# $MAKEFUN_OUTPUT_DIR). stdin/stdout is only a local-dev fallback.

import os
import sys
from heapq import heappush, heappop


def solve_case(data):
    """Solve one case given as bytes; return the answer text (bytes)."""
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    n, m, q = nums[0], nums[1], nums[2]

    # Build adjacency: list per node of (neighbour, weight) tuples.
    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        u = nums[i]
        v = nums[i + 1]
        w = nums[i + 2]
        i += 3
        adj[u].append((v, w))

    # Group queries by source: source -> [(query_index, target), ...]
    by_src = {}
    for qi in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        lst = by_src.get(s)
        if lst is None:
            by_src[s] = [(qi, t)]
        else:
            lst.append((qi, t))

    answers = [-1] * q
    dist = [0] * n          # valid only where stamp[node] == mark
    stamp = [0] * n
    tgt = [0] * n           # tgt[node] == mark means node is a target
    mark = 0

    for s, qlist in by_src.items():
        mark += 1
        for _, t in qlist:
            tgt[t] = mark
        remaining = len(set(t for _, t in qlist))
        settled = {}

        heap = [(0, s)]
        dist[s] = 0
        stamp[s] = mark
        push = heappush
        pop = heappop
        while heap:
            d, u = pop(heap)
            if stamp[u] != mark or d != dist[u]:
                continue
            if tgt[u] == mark:
                settled[u] = d
                remaining -= 1
                if remaining == 0:
                    break
            du = d
            for v, w in adj[u]:
                nd = du + w
                if stamp[v] != mark:
                    stamp[v] = mark
                    dist[v] = nd
                    push(heap, (nd, v))
                elif nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))

        for qi, t in qlist:
            answers[qi] = settled.get(t, -1)

    return ("\n".join(map(str, answers)) + "\n").encode()


def run_file(in_path, out_path):
    with open(in_path, "rb") as f:
        data = f.read()
    out = solve_case(data)
    d = os.path.dirname(out_path)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(out)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    in_files = []
    if os.path.isfile(in_dir):
        in_files = [in_dir]
    elif os.path.isdir(in_dir):
        in_files = sorted(
            os.path.join(in_dir, f)
            for f in os.listdir(in_dir)
            if f.endswith(".in")
        )

    if in_files:
        for in_path in in_files:
            base = os.path.splitext(os.path.basename(in_path))[0]
            run_file(in_path, os.path.join(out_dir, base + ".out"))
        return

    # Local-dev fallback only: stdin in, stdout out.
    sys.stdout.write(solve_case(sys.stdin.buffer.read()).decode())


if __name__ == "__main__":
    main()

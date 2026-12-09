"""64-Maze Blitz solver: minimum 4-directional steps from S to E.

Reads a batch of mazes (line 1 is T; each maze is 'R C' then R rows
of '.', '#', 'S', 'E') and writes one answer per maze: the shortest
path length in steps, or -1 when E is unreachable.

Grading mode: every /input/<id>.in is solved into /output/<id>.out
(MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR override the directories).
With no input files present, the batch is read from stdin and the
answers are printed, which is how the public sample check runs.

The search is bidirectional BFS over the flat grid: frontiers grow
from S and from E, always expanding the smaller frontier one level
at a time, so open mazes settle after exploring roughly the cells
near the middle instead of the whole grid. Distances live in two
flat int lists; walls are tested against the joined row bytes.
"""

import os
import sys

WALL = 35  # '#'


def solve_maze(grid: bytes, rows: int, cols: int) -> int:
    start = grid.find(b"S")
    target = grid.find(b"E")
    if start < 0 or target < 0:
        return -1
    n = rows * cols
    dist_s = [-1] * n
    dist_e = [-1] * n
    dist_s[start] = 0
    dist_e[target] = 0
    front_s = [start]
    front_e = [target]
    depth_s = 0
    depth_e = 0
    best = -1
    g = grid
    c = cols
    last_row_start = n - c
    while front_s and front_e:
        # Expand the smaller frontier by one level.
        if len(front_s) <= len(front_e):
            depth_s += 1
            nxt = []
            append = nxt.append
            ds = dist_s
            de = dist_e
            d = depth_s
            for u in front_s:
                col = u % c
                if col:
                    v = u - 1
                    if ds[v] < 0 and g[v] != WALL:
                        if de[v] >= 0:
                            cand = d + de[v]
                            if best < 0 or cand < best:
                                best = cand
                        else:
                            ds[v] = d
                            append(v)
                if col != c - 1:
                    v = u + 1
                    if ds[v] < 0 and g[v] != WALL:
                        if de[v] >= 0:
                            cand = d + de[v]
                            if best < 0 or cand < best:
                                best = cand
                        else:
                            ds[v] = d
                            append(v)
                if u >= c:
                    v = u - c
                    if ds[v] < 0 and g[v] != WALL:
                        if de[v] >= 0:
                            cand = d + de[v]
                            if best < 0 or cand < best:
                                best = cand
                        else:
                            ds[v] = d
                            append(v)
                if u < last_row_start:
                    v = u + c
                    if ds[v] < 0 and g[v] != WALL:
                        if de[v] >= 0:
                            cand = d + de[v]
                            if best < 0 or cand < best:
                                best = cand
                        else:
                            ds[v] = d
                            append(v)
            front_s = nxt
        else:
            depth_e += 1
            nxt = []
            append = nxt.append
            ds = dist_e
            de = dist_s
            d = depth_e
            for u in front_e:
                col = u % c
                if col:
                    v = u - 1
                    if ds[v] < 0 and g[v] != WALL:
                        if de[v] >= 0:
                            cand = d + de[v]
                            if best < 0 or cand < best:
                                best = cand
                        else:
                            ds[v] = d
                            append(v)
                if col != c - 1:
                    v = u + 1
                    if ds[v] < 0 and g[v] != WALL:
                        if de[v] >= 0:
                            cand = d + de[v]
                            if best < 0 or cand < best:
                                best = cand
                        else:
                            ds[v] = d
                            append(v)
                if u >= c:
                    v = u - c
                    if ds[v] < 0 and g[v] != WALL:
                        if de[v] >= 0:
                            cand = d + de[v]
                            if best < 0 or cand < best:
                                best = cand
                        else:
                            ds[v] = d
                            append(v)
                if u < last_row_start:
                    v = u + c
                    if ds[v] < 0 and g[v] != WALL:
                        if de[v] >= 0:
                            cand = d + de[v]
                            if best < 0 or cand < best:
                                best = cand
                        else:
                            ds[v] = d
                            append(v)
            front_e = nxt
        # Any later meeting costs at least depth_s + depth_e + 1.
        if best >= 0 and depth_s + depth_e + 1 >= best:
            return best
    return best


def solve_batch(data: bytes) -> str:
    tokens = data.split()
    if not tokens:
        return ""
    t = int(tokens[0])
    pos = 1
    answers = []
    for _ in range(t):
        if pos + 1 >= len(tokens):
            break
        rows = int(tokens[pos])
        cols = int(tokens[pos + 1])
        pos += 2
        # Pad each row to cols on its own: a short row must never
        # shift the rows below it out of alignment.
        grid = b"".join(
            row[:cols].ljust(cols, b"#") for row in tokens[pos:pos + rows]
        )
        pos += rows
        answers.append(str(solve_maze(grid, rows, cols)))
    return "\n".join(answers) + ("\n" if answers else "")


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(in_dir):
        names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
    if names:
        os.makedirs(out_dir, exist_ok=True)
        for name in names:
            with open(os.path.join(in_dir, name), "rb") as f:
                data = f.read()
            out_name = name[:-3] + ".out"
            with open(os.path.join(out_dir, out_name), "w") as f:
                f.write(solve_batch(data))
        return
    data = sys.stdin.buffer.read()
    if data.strip():
        sys.stdout.write(solve_batch(data))


if __name__ == "__main__":
    main()

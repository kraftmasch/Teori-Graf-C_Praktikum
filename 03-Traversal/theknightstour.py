import argparse
import random
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

MOVES = [(2, 1), (1, 2), (-1, 2), (-2, 1),
         (-2, -1), (-1, -2), (1, -2), (2, -1)]

sys.setrecursionlimit(10000)


def neighbors(n, r, c, visited):
    for dr, dc in MOVES:
        nr, nc = r + dr, c + dc
        if 0 <= nr < n and 0 <= nc < n and not visited[nr][nc]:
            yield nr, nc


def is_attacking(a, b):
    return (abs(a[0] - b[0]), abs(a[1] - b[1])) in ((1, 2), (2, 1))


def solve(n, start, closed, rng, limit=200000):
    visited = [[False] * n for _ in range(n)]
    path = [start]
    visited[start[0]][start[1]] = True
    steps = [0]

    def dfs(r, c):
        if len(path) == n * n:
            return (not closed) or is_attacking((r, c), start)
        steps[0] += 1
        if steps[0] > limit:         
            return False
        cand = list(neighbors(n, r, c, visited))
        rng.shuffle(cand)            
        cand.sort(key=lambda p: sum(1 for _ in neighbors(n, p[0], p[1], visited)))
        for nr, nc in cand:
            visited[nr][nc] = True
            path.append((nr, nc))
            if dfs(nr, nc):
                return True
            path.pop()
            visited[nr][nc] = False
        return False

    return path if dfs(*start) else None


def find_tour(n, start, closed, seed=None, tries=500):
    rng = random.Random(seed)
    for _ in range(tries):
        p = solve(n, start, closed, rng)
        if p:
            return p
    return None


def print_board(path, n):
    board = [[0] * n for _ in range(n)]
    for i, (r, c) in enumerate(path, 1):
        board[r][c] = i
    w = len(str(n * n))
    for row in board:
        print(" ".join(str(x).rjust(w) for x in row))


def draw(path, n, closed, filename):
    fig, ax = plt.subplots(figsize=(7, 7))
    ax.set_xlim(0, n)
    ax.set_ylim(n, 0)
    ax.set_aspect("equal")
    ax.set_xticks(range(n + 1))
    ax.set_yticks(range(n + 1))
    ax.grid(True, color="lightgray")
    ax.tick_params(labelbottom=False, labelleft=False, length=0)

    pts = [(c + 0.5, r + 0.5) for r, c in path]
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color="black", linewidth=1)
    ax.plot(xs[0], ys[0], "o", color="black", markersize=6)           
    ax.annotate("", xy=pts[-1], xytext=pts[-2],                       
                arrowprops=dict(arrowstyle="-|>", color="black", lw=1.5))
    if closed: 
        ax.plot([xs[-1], xs[0]], [ys[-1], ys[0]], "--", color="red", linewidth=1.2)
    ax.set_title(f"Knight's Tour {n}x{n} - {'Closed' if closed else 'Open'} tour")
    fig.savefig(filename, dpi=150, bbox_inches="tight")
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=8)
    ap.add_argument("--start", type=int, nargs=2, default=[0, 0], metavar=("ROW", "COL"))
    ap.add_argument("--mode", choices=["open", "closed", "both"], default="both")
    ap.add_argument("--seed", type=int, default=None)
    a = ap.parse_args()
    modes = ["open", "closed"] if a.mode == "both" else [a.mode]
    for m in modes:
        closed = m == "closed"
        path = find_tour(a.n, tuple(a.start), closed, a.seed)
        print(f"\n=== {m.upper()} TOUR (mulai di {tuple(a.start)}) ===")
        if not path:
            print("Tidak ditemukan tour (untuk n ganjil closed tour tidak ada).")
            continue
        print_board(path, a.n)
        print("Berakhir di:", path[-1],
              "| menyerang kotak awal:", is_attacking(path[-1], path[0]))
        fn = f"knights_tour_{m}.png"
        draw(path, a.n, closed, fn)
        print("Gambar rute disimpan ke", fn)


if __name__ == "__main__":
    main()

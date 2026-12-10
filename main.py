import os
import sys

# Batch maze solver: minimum 4-directional steps from S to E.
# Reads /input/<id>.in files when present, else standard input.
# Each input starts with T, then T mazes of R C plus R rows.
# Breadth-first search over a flat bytes grid keeps it fast.
# Unreachable exits answer -1, one line per maze.


# Revised: flat-grid BFS with early goal exit.
def solve_batch(data: bytes) -> str:
    lines = data.split(b"\n")
    pos = 0
    total = len(lines)
    while pos < total and not lines[pos].strip():
        pos += 1
    if pos >= total:
        return ""
    t = int(lines[pos].split()[0])
    pos += 1
    out = []
    for _ in range(t):
        while pos < total and not lines[pos].strip():
            pos += 1
        if pos >= total:
            break
        r, c = map(int, lines[pos].split()[:2])
        pos += 1
        rows = []
        for _ in range(r):
            row = lines[pos].rstrip(b"\r") if pos < total else b""
            pos += 1
            if len(row) < c:
                row = row + b"#" * (c - len(row))
            rows.append(row[:c])
        grid = b"".join(rows)
        out.append(str(bfs(grid, r, c)))
    return "\n".join(out) + ("\n" if out else "")


def bfs(grid: bytes, r: int, c: int) -> int:
    start = grid.find(b"S")
    goal = grid.find(b"E")
    if start < 0 or goal < 0:
        return -1
    dist = [-1] * (r * c)
    dist[start] = 0
    queue = [start]
    head = 0
    wall = 35  # '#'
    while head < len(queue):
        u = queue[head]
        head += 1
        d = dist[u] + 1
        col = u % c
        if u >= c:
            v = u - c
            if dist[v] < 0 and grid[v] != wall:
                if v == goal:
                    return d
                dist[v] = d
                queue.append(v)
        if u < (r - 1) * c:
            v = u + c
            if dist[v] < 0 and grid[v] != wall:
                if v == goal:
                    return d
                dist[v] = d
                queue.append(v)
        if col > 0:
            v = u - 1
            if dist[v] < 0 and grid[v] != wall:
                if v == goal:
                    return d
                dist[v] = d
                queue.append(v)
        if col < c - 1:
            v = u + 1
            if dist[v] < 0 and grid[v] != wall:
                if v == goal:
                    return d
                dist[v] = d
                queue.append(v)
    return dist[goal]


def main() -> None:
    in_dir = "/input"
    files = []
    if os.path.isdir(in_dir):
        files = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
    if files:
        os.makedirs("/output", exist_ok=True)
        for name in files:
            with open(os.path.join(in_dir, name), "rb") as f:
                result = solve_batch(f.read())
            out_name = name[:-3] + ".out"
            with open(os.path.join("/output", out_name), "w") as f:
                f.write(result)
    else:
        sys.stdout.write(solve_batch(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()

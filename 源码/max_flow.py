from collections import deque
import sys


def max_flow(n, edges, s, t, trace=False):
    if not (1 <= s <= n and 1 <= t <= n and s != t):
        raise ValueError("源点和汇点必须不同，且编号在 1 到 n 之间")
    residual = [dict() for _ in range(n + 1)]
    for u, v, c in edges:
        if not (1 <= u <= n and 1 <= v <= n and c >= 0):
            raise ValueError("边的端点或容量不合法")
        residual[u][v] = residual[u].get(v, 0) + c
        residual[v].setdefault(u, 0)

    total = 0
    while True:
        parent = {s: None}
        queue = deque([s])
        while queue and t not in parent:
            u = queue.popleft()
            for v, cap in residual[u].items():
                if cap > 0 and v not in parent:
                    parent[v] = u
                    queue.append(v)
        if t not in parent:
            return total, set(parent)

        path = [t]
        while path[-1] != s:
            path.append(parent[path[-1]])
        path.reverse()
        arcs = list(zip(path, path[1:]))
        delta = min(residual[u][v] for u, v in arcs)
        for u, v in arcs:
            residual[u][v] -= delta
            residual[v][u] += delta
        total += delta
        if trace:
            print(" -> ".join(map(str, path)), f"  增广量 {delta}，累计 {total}")


def solve(stream):
    n, m, s, t = map(int, stream.readline().split())
    if m < 0:
        raise ValueError("边数不能为负")
    edges = [tuple(map(int, stream.readline().split())) for _ in range(m)]
    total, side = max_flow(n, edges, s, t, trace=True)
    cut = sum(c for u, v, c in edges if u in side and v not in side)
    print("源点侧顶点：", sorted(side))
    print(f"最大流 = {total}，最小割容量 = {cut}")


if __name__ == "__main__":
    solve(sys.stdin)

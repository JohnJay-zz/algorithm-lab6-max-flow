from random import Random
from max_flow import max_flow


def cut_capacity(edges, side):
    return sum(c for u, v, c in edges if u in side and v not in side)


def cut_capacities(n, edges, s, t):
    middle = sorted(set(range(1, n + 1)) - {s, t})
    for mask in range(1 << len(middle)):
        side = {s} | {v for i, v in enumerate(middle) if mask >> i & 1}
        yield cut_capacity(edges, side)


def check():
    rng = Random(2026)
    count = 0
    for n in range(2, 9):
        nodes = range(1, n + 1)
        for _ in range(100):
            s, t = rng.sample(nodes, 2)
            edges = [(*rng.sample(nodes, 2), rng.randrange(10))
                     for _ in range(rng.randrange(n * n + 1))]
            flow, side = max_flow(n, edges, s, t)
            best = min(cut_capacities(n, edges, s, t))
            if s not in side or t in side or flow != best or cut_capacity(edges, side) != best:
                raise AssertionError((n, edges, s, t, flow, best, side))
            count += 1
    print(f"随机测试通过：{count} 组，最大流与枚举得到的最小割容量全部相等。")


if __name__ == "__main__":
    check()

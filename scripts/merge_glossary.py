#!/usr/bin/env python3
"""合并术语表分片，生成 data/glossary.tsv。"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CHUNK = 120


def load_zh(path):
    rows = {}
    if not path.exists():
        return rows
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = line.split("\t")
        if len(cells) >= 2 and cells[0].strip().isdigit():
            rows[int(cells[0])] = cells[1].strip()
    return rows


OVERRIDES = {
    "array": "数组", "key": "关键字", "satellite data": "卫星数据",
    "loop invariant": "循环不变式", "running time": "运行时间",
    "worst-case running time": "最坏情况运行时间", "average-case running time": "平均情况运行时间",
    "asymptotic notation": "渐近记号", "recurrence": "递归式", "divide-and-conquer": "分治",
    "merge sort": "归并排序", "insertion sort": "插入排序", "quicksort": "快速排序",
    "heapsort": "堆排序", "binary search tree": "二叉搜索树", "red-black tree": "红黑树",
    "hash table": "散列表", "dynamic programming": "动态规划", "greedy algorithm": "贪心算法",
    "amortized analysis": "摊还分析", "minimum spanning tree": "最小生成树",
    "single-source shortest paths": "单源最短路径", "all-pairs shortest paths": "全源最短路径",
    "maximum flow": "最大流", "bipartite graph": "二分图", "matching": "匹配",
    "stable matching": "稳定匹配", "flow network": "流网络", "residual network": "残量网络",
    "augmenting path": "增广路径", "cut": "割", "heap": "堆", "priority queue": "优先队列",
    "linked list": "链表", "stack": "栈", "queue": "队列", "root": "根", "leaf": "叶",
    "vertex": "顶点", "edge": "边", "path": "路径", "cycle": "环",
    "directed acyclic graph": "有向无环图", "topological sort": "拓扑排序",
    "strongly connected component": "强连通分量", "breadth-first search": "广度优先搜索",
    "depth-first search": "深度优先搜索", "approximation algorithm": "近似算法",
    "randomized algorithm": "随机化算法", "probabilistic analysis": "概率分析",
    "indicator random variable": "指示器随机变量", "expected value": "期望值",
    "variance": "方差", "permutation": "排列", "summation": "求和", "series": "级数",
    "matrix": "矩阵", "determinant": "行列式", "polynomial": "多项式",
}


def main():
    source = []
    for line in (DATA / "index_terms.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        cells = line.split("\t")
        if len(cells) >= 4 and cells[0].strip():
            source.append(cells[:4])
    zh = {}
    for idx in range(1, (len(source) - 1) // CHUNK + 2):
        zh.update({(idx, k): v for k, v in load_zh(DATA.parent / "work" / "glossary" / f"chunk-{idx:02d}.zh.tsv").items()})
    out = []
    missing = 0
    for i, (en, _, note, chapter) in enumerate(source):
        if ", continued" in en.lower():
            continue
        idx = i // CHUNK + 1
        cn = OVERRIDES.get(en.lower().strip(), zh.get((idx, i % CHUNK + 1), ""))
        if not cn:
            missing += 1
        out.append((en, cn, note, chapter))
    (DATA / "glossary.tsv").write_text(
        "en\tzh\tnote\tchapter\n" + "\n".join("\t".join(r) for r in out) + "\n",
        encoding="utf-8",
    )
    print(f"{len(out)} terms, missing {missing}")


if __name__ == "__main__":
    main()

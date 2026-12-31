class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        nodes = defaultdict(set)
        for u, v in edges:
            nodes[u].add(v)
            nodes[v].add(u)

        n = len(nodes)
        return next(
            node
            for node, neighbors in nodes.items()
            if len(neighbors) == n - 1
        )

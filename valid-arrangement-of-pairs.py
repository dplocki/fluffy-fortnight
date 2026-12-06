class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        degree = defaultdict(int)


        def visit(node):
            while node in graph and graph[node]:
                nextNode = graph[node].pop()
                yield from visit(nextNode)

            yield node


        for left, right in pairs:
            graph[left].append(right)
            degree[left] += 1
            degree[right] -= 1

        start = next((node for node, d in degree.items() if d == 1), pairs[0][0])
        return [
            [left, right]
            for left, right in pairwise(reversed(list(visit(start))))
        ]

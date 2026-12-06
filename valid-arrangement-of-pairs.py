class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        degree = defaultdict(int)

        for left, right in pairs:
            graph[left].append(right)
            degree[left] += 1
            degree[right] -= 1

        path = []
        stack = [
            next((node for node, d in degree.items() if d == 1), pairs[0][0]) # starting node
        ]
        while stack:
            node = stack[-1]
            if graph[node]:
                stack.append(graph[node].pop())
            else:
                path.append(stack.pop())

        path.reverse()

        return [
            [left, right]
            for left, right in pairwise(path)
        ]

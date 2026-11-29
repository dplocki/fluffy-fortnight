class Groups:
    def __init__(self, n: int):
        self.parents = { i:i for i in range(n) }

    def get_group(self, n: int):
        root = n

        while self.parents[root] != root:
            root = self.parents[root]

        while self.parents[n] != root:
            self.parents[n], n = root, self.parents[n]

        return root

    def unite(self, a: int, b: int):
        root_a, root_b = self.get_group(a), self.get_group(b)
        self.parents[root_b] = root_a


class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        groups = Groups(n)
        members = {p: {p} for p in range(n)}
        banned = {p: set() for p in range(n)}

        for a, b in restrictions:
            banned[a].add(b)
            banned[b].add(a)

        result = []
        for a, b in requests:
            root_a, root_b = groups.get_group(a), groups.get_group(b)

            if root_a == root_b:
                result.append(True)
                continue

            if not members[root_a].isdisjoint(banned[root_b]):
                result.append(False)
                continue

            groups.unite(root_a, root_b)
            members[root_a] |= members[root_b]
            banned[root_a] |= banned[root_b]
            result.append(True)

        return result

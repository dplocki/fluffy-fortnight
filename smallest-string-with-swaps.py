class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parents = list(range(n))
        sizes = [1] * n


        def get_parent(start: int) -> int:
            result = start
            while parents[result] != result:
                result = parents[result]

            while parents[start] != result:
                parents[start], start = result, parents[start]

            return result


        letters_groups = { i: [s[i]] for i in range(n) }
        for a, b in pairs:
            parent_a, parent_b = get_parent(a), get_parent(b)

            if parent_a == parent_b:
                continue

            if sizes[parent_a] < sizes[parent_b]:
                parent_a, parent_b = parent_b, parent_a

            parents[parent_b] = parent_a
            sizes[parent_b] += sizes[parent_a]

        groups = defaultdict(list)
        for i in range(n):
            groups[get_parent(i)].append(i)

        result = [None] * n
        for group in groups.values():
            letters = sorted(s[i] for i in group)
            for index, letter in zip(group, letters):
                result[index] = letter

        return ''.join(result)

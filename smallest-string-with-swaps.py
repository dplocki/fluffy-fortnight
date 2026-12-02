class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        letters_groups = { i: [s[i]] for i in range(n) }
        parents = list(range(n))


        def get_parent(start: int):
            index = start
            while parents[index] != index:
                index = parents[index]

            parents[start] = index
            return index


        for a, b in pairs:
            a, b = min(a, b), max(a, b)
            parent_a = get_parent(a)
            parent_b = get_parent(b)

            if parent_a != parent_b:
                letters_groups[parent_a] += letters_groups[parent_b]
                parents[parent_b] = parent_a
                del letters_groups[parent_b]

        for letters_group in letters_groups.values():
            letters_group.sort(reverse=True)

        result = []
        for index in parents:
            result.append(letters_groups[get_parent(index)].pop())

        return ''.join(result)

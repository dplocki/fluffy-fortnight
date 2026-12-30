class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        distincts = [i for i, c in Counter(arr).items() if c == 1]
        if len(distincts) >= k:
            return distincts[k - 1]
        
        return ''

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        s_len = len(s)
        no_subsequence, used_subsequence = 0, 0

        for t_letter in t:
            if no_subsequence < s_len and s[no_subsequence] == t_letter:
                no_subsequence += 1
            
            no_subsequence = max(no_subsequence, used_subsequence + 1)
            if used_subsequence < s_len and s[used_subsequence] == t_letter:
                used_subsequence += 1

            if no_subsequence >= s_len:
                return True
        
        return False

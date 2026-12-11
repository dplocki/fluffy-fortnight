class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        s_len, t_len = len(s), len(t)


        @cache
        def internal(s_index: int, t_index: int, use_replacement: bool) -> bool:
            if s_index >= s_len:
                return True
        
            if t_index >= t_len:
                return False

            if s[s_index] == t[t_index]:
                return internal(s_index + 1, t_index + 1, use_replacement)

            result = internal(s_index, t_index + 1, use_replacement)
            if use_replacement:
                return result
                
            return result or internal(s_index + 1, t_index + 1, True)


        return internal(0, 0, False)

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        s1_len, s2_len = len(s1), len(s2)


        @cache
        def s1_ahead(index_1: int, index_2: int, rest: int):
            if index_2 == s2_len:
                return index_1 == s1_len and rest == 0
            elif s2[index_2].isalpha():
                if rest == 0 and index_1 != s1_len and s1[index_1].isalpha():
                    if s1[index_1] != s2[index_2]:
                        return False
                    
                    return s1_ahead(index_1 + 1, index_2 + 1, 0)
                else:
                    if rest >= 1:
                        return s1_ahead(index_1, index_2 + 1, rest - 1)
                    
                    return s2_ahead(index_1, index_2 + 1, 1)
            else:
                number, index = 0, index_2
                while index < s2_len and s2[index].isdigit():
                    number = number * 10 + int(s2[index])
                    if (
                        rest >= number and s1_ahead(index_1, index + 1, rest - number)
                    ) or (
                        rest < number and s2_ahead(index_1, index + 1, number - rest)
                    ):
                        return True

                    index += 1

                return False


        @cache
        def s2_ahead(index_1: int, index_2: int, rest: int):
            if index_1 == s1_len:
                return index_2 == s2_len and rest == 0
            elif s1[index_1].isalpha():
                if rest == 0 and index_2 != s2_len and s2[index_2].isalpha():
                    if s1[index_1] != s2[index_2]:
                        return False
                    
                    return s1_ahead(index_1 + 1, index_2 + 1, 0)
                else:
                    if rest >= 1:
                        return s2_ahead(index_1 + 1, index_2, rest - 1)
                    
                    return s1_ahead(index_1 + 1, index_2, 1)
            else:
                number, index = 0, index_1
                while index < s1_len and s1[index].isdigit():
                    number = number * 10 + int(s1[index])
                    if (
                        rest >= number and s2_ahead(index + 1, index_2, rest - number)
                    ) or (
                        rest < number and s1_ahead(index + 1, index_2, number - rest)
                    ):
                        return True

                    index += 1

                return False


        return s1_ahead(0, 0, 0)

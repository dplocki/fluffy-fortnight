class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        prefix_word = ''
        for word in words:
            prefix_word += word
            if prefix_word == s:
                return True
        
        return False

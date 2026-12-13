class Solution:
    def replaceDigits(self, s: str) -> str:
        prev = None
        result = []
        for index, letter in enumerate(s):
            if index & 1 == 1:
                result.append(chr(int(letter) + ord(s[index - 1])))
            else:
                result.append(letter)

        return ''.join(result)

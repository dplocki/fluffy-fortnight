class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for letter in s:
            if (stack and (
                    (letter == 'a' and stack[-1] == 'z')
                    or (letter == 'z' and stack[-1] == 'a')
                    or (abs(ord(stack[-1]) - ord(letter)) == 1)
            )):
                stack.pop()
                continue

            stack.append(letter)

        return ''.join(stack)

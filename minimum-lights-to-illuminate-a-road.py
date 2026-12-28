class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        street = [0] * n

        previous = 0
        for index, value in enumerate(lights):
            previous = max(value + 1 if value > 0 else 0, previous - 1)
            street[index] = previous

        for index in range(n - 2, -1, -1):
            street[index] = max(street[index], street[index + 1] - 1)

        result = 0
        count_zeros = 0
        for value in street:
            if value == 0:
                count_zeros += 1
            else:
                result += (count_zeros + 2) // 3
                count_zeros = 0

        return result + (count_zeros + 2) // 3

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        lcm_ab = math.lcm(a, b)
        lcm_ac = math.lcm(a, c)
        lcm_bc = math.lcm(b, c)
        lcm_abc = math.lcm(lcm_ab, c)


        def internal(n: int) -> int:
            return (
                n // a + n // b + n // c
                - n // lcm_ab - n // lcm_ac - n // lcm_bc
                + n // lcm_abc
            )


        left, right = 1, 2 * 10**9
        while left < right:
            middle = (left + right) >> 1
            if internal(middle) >= n:
                right = middle
            else:
                left = middle + 1

        return left

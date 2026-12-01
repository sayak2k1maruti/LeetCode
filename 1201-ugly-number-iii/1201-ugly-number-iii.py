from math import lcm

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab, ac, bc = lcm(a, b), lcm(a, c), lcm(b, c)
        abc = lcm(ab, c)
        lo, hi = 1, 2 * 10**9
        while lo < hi:
            m = (lo + hi) // 2
            cnt = m//a + m//b + m//c - m//ab - m//ac - m//bc + m//abc
            if cnt < n: lo = m + 1
            else: hi = m
        return lo
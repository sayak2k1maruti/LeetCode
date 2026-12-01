from math import lcm
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = lcm(a,b)
        bc = lcm(b,c)
        ca = lcm(a,c)
        abc = lcm(ab,c)
        
        def countUgly(ugly):
            return ugly//a + ugly//b + ugly//c - ugly//ab - ugly//bc - ugly//ca + ugly//abc

        low,high = min(a,b,c) , min(a,b,c) * n
        # while countUgly(ugly) >= n:
        #     ugly -= 1
        # return ugly +1
        while low < high:
            mid = (low + high)//2
            if countUgly(mid) < n:
                low = mid + 1
            else:
                high = mid
        return low
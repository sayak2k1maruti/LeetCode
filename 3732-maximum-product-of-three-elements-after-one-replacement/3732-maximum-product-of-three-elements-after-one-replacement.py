import heapq
import math
N = 10**5
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a,b = heapq.nlargest(2, map(abs, nums))
        if not a or not b:
            return 0
        return a*b*N
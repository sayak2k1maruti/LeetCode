import heapq
import math
N = 10**5
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        top_two = heapq.nlargest(2, [abs(i) for i in nums])
        if 0 in top_two:
            return 0
        return math.prod(top_two) * N
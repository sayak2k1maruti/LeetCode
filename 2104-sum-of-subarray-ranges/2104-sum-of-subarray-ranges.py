class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans = 0
        for i in range(len(nums)):
            lo = hi = nums[i]
            for j in range(i, len(nums)):
                lo = min(lo, nums[j])
                hi = max(hi, nums[j])
                ans += hi - lo
        return ans
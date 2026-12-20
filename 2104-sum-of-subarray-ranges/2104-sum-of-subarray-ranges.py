class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        dp = [[None]*len(nums) for i in range(len(nums))]
        def minmax(l,r):
            if dp[l][r] is not None:
                return dp[l][r]
            elif l==r:
                dp[l][r] =  nums[l],nums[l]
            else:
                a,b = minmax(l+1,r)
                dp[l][r] =  min(nums[l],a),max(nums[l],b)
            return dp[l][r]
        ans = 0 
        for i in range(len(nums)):
            for j in range(i,len(nums)):
                a,b = minmax(i,j)
                ans += b - a
        return ans
        
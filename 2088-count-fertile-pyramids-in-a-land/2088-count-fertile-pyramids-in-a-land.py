class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m,n = len(grid), len(grid[0])
        dp= {}
        def check(x,y,is_rev):
            if x<0 or y<0 or x>=m or y>=n:
                return 0
            key = (x,y,is_rev)
            if key in dp:
                return dp[(x,y,is_rev)]
            elif not grid[x][y]:
                return 0
            x = x+1 if not is_rev else x-1
            dp[key] = 1 + min(
                check(x,y-1,is_rev),
                check(x,y,is_rev),
                check(x,y+1,is_rev)
            )
            #dp[key] = 1 + min(check(x+1 if not is_rev else x-1,i,is_rev) for i in range(y-1,y+2))
            return dp[key]
        ans = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j]:
                    ans +=  check(i,j,False) - 1 +  check(i,j,True) - 1
        return ans
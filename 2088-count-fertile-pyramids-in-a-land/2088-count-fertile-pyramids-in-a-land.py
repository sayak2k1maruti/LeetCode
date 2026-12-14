class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m,n = len(grid), len(grid[0])
        dp1 = [[None]*n for i in range(m)]
        dp2 = [[None]*n for i in range(m)]
        dp = {
            True : dp1,
            False : dp2
        }
        def check(x,y,is_rev):
            if x<0 or y<0 or x>=m or y>=n:
                return 0

            if dp[is_rev][x][y] is not None:
                return dp[is_rev][x][y]

            elif not grid[x][y]:
                return 0
            dp[is_rev][x][y] = 1 + min(check(x+1 if not is_rev else x-1,i,is_rev) for i in range(y-1,y+2))
            return dp[is_rev][x][y]
        ans = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j]:
                    ans +=  check(i,j,False) - 1 +  check(i,j,True) - 1
        return ans
from functools import cache
class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m,n = len(grid), len(grid[0])

        @cache
        def check(x,y,is_rev):
            if x<0 or y<0 or x>=m or y>=n:
                return 0
            elif not grid[x][y]:
                return 0
            x = x+1 if not is_rev else x-1
            return 1 + min(check(x,i,is_rev) for i in range(y-1,y+2))

        ans = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j]:
                    ans +=  check(i,j,False) - 1 +  check(i,j,True) - 1
        return ans
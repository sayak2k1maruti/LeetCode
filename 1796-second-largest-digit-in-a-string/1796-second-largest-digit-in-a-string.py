class Solution:
    def secondHighest(self, s: str) -> int:
        a,b=-float('inf'),-float('inf')
        for c in s:
            if c.isnumeric():
                n = int(c)
                if n < b or n==a or n==b:
                    continue
                elif n > a:
                    b,a = a,n
                elif n >b:
                    b = n
        return b if b!=-float('inf') else -1
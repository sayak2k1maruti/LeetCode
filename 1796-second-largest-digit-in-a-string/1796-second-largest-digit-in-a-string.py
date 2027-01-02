class Solution:
    def secondHighest(self, s: str) -> int:
        a,b=-1,-1
        for c in s:
            if c.isnumeric():
                n = int(c)
                if n < b or n==a or n==b:
                    continue
                elif n > a:
                    b,a = a,n
                elif n >b:
                    b = n
        return b 
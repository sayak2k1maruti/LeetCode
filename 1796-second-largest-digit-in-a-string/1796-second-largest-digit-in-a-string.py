class Solution:
    def secondHighest(self, s: str) -> int:
        a,b=-1,-1
        for c in s:
            if c.isdecimal():
                n = int(c)
                if n>a:
                    a,b = n,a
                elif a>n and n>b:
                    b = n
        return b 
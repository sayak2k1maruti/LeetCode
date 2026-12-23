class Solution:
    def appealSum(self, s: str) -> int:
        last = {}     
        cur = 0        
        total = 0

        for i in range(len(s)):
            ch = s[i]
            cur += i - last.get(ch, -1)   # starts that gain +1
            last[ch] = i
            total += cur

        return total
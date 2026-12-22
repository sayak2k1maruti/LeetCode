class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts = [0]*26
        a = ord('a')
        for c in s:
            counts[ord(c)-a]+=1
        counts=sorted([i for i in counts if i],reverse=True)
        return sum(counts[k:])

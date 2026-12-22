class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count_map = defaultdict(int)
        for c in s:
            count_map[c]+=1
        return sum(sorted(count_map.values(),reverse=True)[k:])

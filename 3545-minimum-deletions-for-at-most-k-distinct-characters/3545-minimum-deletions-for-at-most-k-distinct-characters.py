
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count_map = Counter(s)
        return sum(sorted(count_map.values())[:len(count_map)-k]) if k<len(count_map) else 0
        # return sum(heapq.nsmallest(len(count_map)-k, count_map.values()))  if k<len(count_map) else 0
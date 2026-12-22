from collections import Counter
import heapq
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count_map = Counter(s)
        return sum(heapq.nsmallest(len(count_map)-k, count_map.values()))  if k<len(count_map) else 0
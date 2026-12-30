class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        counter = Counter(arr)
        for a in arr:
            if counter[a] == 1:
                k-=1
                if k==0:
                    return a
        return ""
        
class Solution:
    def replaceDigits(self, s: str) -> str:
        arr = [int(c) if c.isnumeric() else ord(c) for c in s]
        for i in range(1,len(arr),2):
            arr[i] = arr[i] + arr[i-1]
        return ''.join(map(chr,arr))
        
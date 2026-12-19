class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        indx = 0
        for word in words:
            if indx == len(s):
                return True
            if indx + len(word) > len(s):
                return False
            for c in word:
                if c != s[indx]:
                    return False
                indx += 1
        return indx >= len(s)

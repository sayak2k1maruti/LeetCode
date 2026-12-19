class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        indx = 0
        for word in words:
            if not s.startswith(word,indx):
                return False
            indx += len(word)
            if indx == len(s):
                return True
        return indx >= len(s)

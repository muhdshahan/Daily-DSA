class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        rslt = 0
        for i in range(len(chars)):
            if chars[i] in word:
                rslt += min(limits[i], word.count(chars[i]))
        return rslt
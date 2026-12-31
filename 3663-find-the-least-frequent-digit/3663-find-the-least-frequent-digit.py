class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        n = str(n)
        value = n[0]
        freq = len(n)
        same = []
        for i in n:
            if n.count(i) <= freq:
                if n.count(i)==freq:
                    same.append(i)
                else:
                    same = []
                value = i
                freq = n.count(i)
                same.append(i)
        return int(min(same))
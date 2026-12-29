class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        if x < 70:
            while x<70 and t-fastRate >=0:
                t-=fastRate
                x+=1
        if t>=slowRate and x>=70:
            while t-slowRate >=0 and x<100:
                t-=slowRate
                x+= 1
        return x
from bisect import bisect_right
class Solution:
    def minDecreasingSub(self, arr):
        # code here
        tails = []
        for x in arr:
            ind = bisect_right(tails, x)
            if ind == len(tails):
                tails.append(x)
            else:
                tails[ind] = x
        return len(tails)

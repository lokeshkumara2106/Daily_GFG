from collections import deque
class Solution:
    def largestPermutation(self, arr: list[int]) -> list[int]:
        res = deque()
        for x in arr:
            if not res:
                res.append(x)
            elif x >= res[0]:
                res.appendleft(x)
            else:
                res.append(x)
        return list(res)

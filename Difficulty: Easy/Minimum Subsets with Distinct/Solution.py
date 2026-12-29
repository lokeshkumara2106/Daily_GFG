class Solution:
    def minSubsets(self, arr: list[int]) -> int:
        # code here
        d={}
        res=1
        for num in arr:
            d[num]=d.get(num,0)+1
            res=max(res,d[num])
        return res

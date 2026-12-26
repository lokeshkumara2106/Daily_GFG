class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
        if n < 3 or n > 2 * (r - l) + 1:
            return [-1]
        inc_len = max(2, n - (r - l))
        dec_len = n - inc_len
        res = []
        for x in range(r - inc_len + 1, r + 1):
            res.append(x)
        for x in range(r - 1, r - dec_len - 1, -1):
            res.append(x)
        return res

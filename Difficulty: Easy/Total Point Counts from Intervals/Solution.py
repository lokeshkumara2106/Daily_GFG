class Solution:
    def pointCounts(self, n: int, intervals: list[list[int]]) -> list[int]:
        count = [0] * (n + 1)
        for l, r, c in intervals:
            count[l] += c
            if r + 1 < n:
                count[r + 1] -= c
        for i in range(1, n):
            count[i] += count[i - 1]
        return count[:n]

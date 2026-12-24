class Solution:
    def longestEqualK(self, arr: list[int], k: int) -> int:
        left = 0
        total = 0
        ans = 1
        for right in range(len(arr)):
            total += arr[right]
            while True:
                target = max(arr[left:right + 1])
                operations = target * (right - left + 1) - total
                if operations <= k:
                    break
                total -= arr[left]
                left += 1
            ans = max(ans, right - left + 1)
        return ans

class Solution:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        MOD = 10**9 + 7
        k = len(arr)
        if n < k:
            return arr[n]
        # Calculate initial product
        prod = 1
        for x in arr:
            prod = (prod * x) % MOD
        while len(arr) <= n:
            num = prod
            arr.append(num)
            # Remove oldest element and include new element
            old = arr[-k-1]
            if old % MOD == 0:
                # Modular inverse doesn't exist
                # Fall back to direct multiplication
                prod = 1
                for x in arr[-k:]:
                    prod = (prod * x) % MOD
            else:
                prod = (prod * pow(old, MOD-2, MOD)) % MOD
                prod = (prod * num) % MOD
        return arr[n]

class Solution:
    def subarrayRanges(self, arr: list[int]) -> int:
        n = len(arr)

        prev_greater = [-1] * n
        next_greater = [n] * n
        prev_smaller = [-1] * n
        next_smaller = [n] * n

        st = []

        # Previous Greater Element
        for i in range(n):
            while st and arr[st[-1]] <= arr[i]:
                st.pop()

            prev_greater[i] = st[-1] if st else -1
            st.append(i)

        st = []

        # Next Greater Element
        for i in range(n - 1, -1, -1):
            while st and arr[st[-1]] < arr[i]:
                st.pop()

            next_greater[i] = st[-1] if st else n
            st.append(i)

        st = []

        # Previous Smaller Element
        for i in range(n):
            while st and arr[st[-1]] >= arr[i]:
                st.pop()

            prev_smaller[i] = st[-1] if st else -1
            st.append(i)

        st = []

        # Next Smaller Element
        for i in range(n - 1, -1, -1):
            while st and arr[st[-1]] > arr[i]:
                st.pop()

            next_smaller[i] = st[-1] if st else n
            st.append(i)

        max_sum = 0
        min_sum = 0

        for i in range(n):
            left_max = i - prev_greater[i]
            right_max = next_greater[i] - i

            left_min = i - prev_smaller[i]
            right_min = next_smaller[i] - i

            max_sum += arr[i] * left_max * right_max
            min_sum += arr[i] * left_min * right_min

        return max_sum - min_sum

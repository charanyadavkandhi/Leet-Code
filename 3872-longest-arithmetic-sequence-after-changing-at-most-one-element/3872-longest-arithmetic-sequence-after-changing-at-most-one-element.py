class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        left = [2] * n
        right = [2] * n
        left[0] = 1
        right[n - 1] = 1

        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = 0
        for i in range(n):
            if i > 0:
                ans = max(ans, left[i - 1] + 1)
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)
            if i == 0 or i == n - 1:
                continue

            gap = nums[i + 1] - nums[i - 1]
            if gap % 2 != 0:
                continue

            d = gap // 2
            length = 3
            if i > 1 and nums[i - 1] - nums[i - 2] == d:
                length += left[i - 1] - 1
            if i < n - 2 and nums[i + 2] - nums[i + 1] == d:
                length += right[i + 1] - 1
            ans = max(ans, length)

        return ans
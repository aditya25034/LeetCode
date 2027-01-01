class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_sum = nums[0]
        curr_sum = float("-inf")
        for i in nums:
            if curr_sum < 0:
                curr_sum = 0
            curr_sum += i
            max_sum = max(max_sum , curr_sum)

        return max_sum

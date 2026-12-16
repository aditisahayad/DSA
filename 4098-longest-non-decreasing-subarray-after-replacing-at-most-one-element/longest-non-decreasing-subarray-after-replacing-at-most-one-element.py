from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        prev_subarray_len = 0
        i = 0
        result = 1

        while i < n:
            j = i
            # Find the end of the current non-decreasing subarray
            while j + 1 < n and nums[j] <= nums[j + 1]:
                j += 1

            curr_len = j - i + 1

            # Case 1: Extend current subarray by replacing 1 adjacent element (capped at n)
            result = max(result, min(curr_len + 1, n))

            # Case 2: Merge previous and current subarrays by replacing either nums[i-1] or nums[i]
            if i >= 2:
                change_left = (nums[i - 2] <= nums[i])
                change_curr = (i + 1 < n and nums[i - 1] <= nums[i + 1])

                if change_left or change_curr:
                    result = max(result, prev_subarray_len + curr_len)

            prev_subarray_len = curr_len
            i = j + 1

        return result
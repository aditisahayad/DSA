from typing import List


class Solution:

    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)

        # पूरे array का total sum निकाल लें [00:05:19]
        total_sum = sum(nums)

        left_sum = 0
        min_diff = float('inf')
        ans_index = -1

        for i in range(n):
            # Left side का cumulative sum अपडेट करें [00:10:09]
            left_sum += nums[i]

            # Right side का sum निकालें [00:07:21]
            right_sum = total_sum - left_sum

            # Left और Right में elements की संख्या [00:08:13]
            n1 = i + 1
            n2 = n - n1

            # Left और Right का integer average निकालें [00:19:09]
            left_avg = left_sum // n1
            # आखिरी index पर zero division से बचने के लिए check [00:15:34]
            right_avg = 0 if i == n - 1 else (right_sum // n2)

            # दोनों averages का absolute difference [00:20:23]
            diff = abs(left_avg - right_avg)

            # अगर नया minimum difference मिले तो result और index अपडेट करें [00:20:33]
            if diff < min_diff:
                min_diff = diff
                ans_index = i

        return ans_index
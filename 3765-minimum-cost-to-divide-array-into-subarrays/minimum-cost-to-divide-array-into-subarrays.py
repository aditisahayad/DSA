from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        
        # Prefix sums for nums and cost
        prefix_nums = [0] * n
        prefix_cost = [0] * n
        prefix_nums[0] = nums[0]
        prefix_cost[0] = cost[0]
        
        for i in range(1, n):
            prefix_nums[i] = prefix_nums[i - 1] + nums[i]
            prefix_cost[i] = prefix_cost[i - 1] + cost[i]
            
        memo = [-1] * (n + 1)
        
        def solve(l: int) -> int:
            if l == n:
                return 0
            if memo[l] != -1:
                return memo[l]
            
            cost_before_start = prefix_cost[l - 1] if l > 0 else 0
            remaining_cost_sum = prefix_cost[n - 1] - cost_before_start
            
            best = float('inf')
            for r in range(l, n):
                subarray_cost_sum = prefix_cost[r] - cost_before_start
                curr_sub_cost = (prefix_nums[r] * subarray_cost_sum) + (k * remaining_cost_sum)
                best = min(best, curr_sub_cost + solve(r + 1))
                
            memo[l] = best
            return best
            
        return solve(0)
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        a = b = 0
        for x in nums:
            size = abs(x)
            if size > a:
                a, b = size, a
            elif size > b:
                b = size
        return a * b * 100000
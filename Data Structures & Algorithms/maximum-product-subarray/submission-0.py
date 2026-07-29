class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        min_prod, max_prod = 1, 1
        res = nums[0]
        for n in nums:
            temp = min_prod
            min_prod = min(min_prod*n, max_prod*n, n)
            max_prod = max(temp*n, max_prod*n, n)
            res = max(res, max_prod)
        return res
class Solution:
    def twoSumLessThanK(self, nums: List[int], k: int) -> int:
        maxSum = -1

        l = 0
        r = 1
        while l < len(nums):

            while r < len(nums):
                s = nums[l] + nums[r]
                if nums[l] + nums[r] < k:
                    maxSum = max(maxSum, s)
                r += 1
            l+= 1
            r = l+ 1

        
        return maxSum
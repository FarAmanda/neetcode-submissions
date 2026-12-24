class Solution:
    def applyOperations(self, nums: List[int]) -> List[int]:
        l = 0
        r = 1
        z = 0

        while r < len(nums):
            if nums[l] == nums[r]:
                nums[l] *= 2
                nums[r] = 0

            l+= 1
            r+= 1

        z = 0
        r = 1

        while r < len(nums):
            if nums[z] == 0 and nums[r] != 0:
                nums[z] = nums[r]
                nums[r] = 0
                z+= 1

            elif nums[z] != 0:
                z+= 1

            r += 1
                



        return nums


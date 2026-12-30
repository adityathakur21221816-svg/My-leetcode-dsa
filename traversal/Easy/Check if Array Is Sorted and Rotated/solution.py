class Solution(object):
    def check(self, nums):
        count = 0
        n = len(nums)
        for i in range(len(nums)):
            if nums[i] > nums[(i+1)%n]:
                count +=1

        return count <= 1
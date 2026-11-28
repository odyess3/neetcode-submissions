class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:

        length = len(nums)

        for i in range(len(nums)):
            if nums[i] == val:
                nums[i] = 101
                length-=1
        
        nums.sort()
        return length

        
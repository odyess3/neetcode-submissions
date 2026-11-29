class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        current = 0
        num = nums[0]
        maxx = 0

        for i in range(len(nums)):

            if nums[i] == num:
                current+=1
            else:
                current -=1
            
            if current == 0:
                num = nums[i]
                current +=1
        

        return num
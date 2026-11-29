class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:

        l = 0
        count = 0

        for r in range(len(nums)):

            if nums[l] != nums[r]:
                l+=1
                count+=1
            

            nums[l] = nums[r]
            
        

        return l+1


        
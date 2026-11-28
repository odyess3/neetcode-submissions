class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        dict1 = {}
        big = 0
        big_num = 0

        for i , n in enumerate(nums):

            dict1[nums[i]] = 1 + dict1.get(nums[i], 0)

            big = max(big,dict1[nums[i]])
            
            if big == dict1[nums[i]]:
                big_num = nums[i]
        
        return big_num
            
        
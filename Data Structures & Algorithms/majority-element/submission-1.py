class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        dict1 = {}
        big = 0
        big_num = 0
        max_count = 0

        for i , n in enumerate(nums):

            dict1[nums[i]] = 1 + dict1.get(nums[i], 0)

            if dict1[n] > max_count:
                max_count = dict1[n]
                big_num = n
                
            print(f"{dict1[n]}  {max_count}")
        
        return big_num
            
        
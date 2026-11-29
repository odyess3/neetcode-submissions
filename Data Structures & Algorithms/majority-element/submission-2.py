class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        dict1 = {}
        high_count = 0
        max_num = 0



        for i in range(len(nums)):
            dict1[nums[i]] = 1 + dict1.get(nums[i], 0)

            if  dict1[nums[i]] > high_count:
                high_count = dict1[nums[i]]
                max_num = nums[i]
        

        return max_num


        
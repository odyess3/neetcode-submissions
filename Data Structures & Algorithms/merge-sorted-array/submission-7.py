class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """

        T = len(nums1)-1
        i = m -1
        j = n -1

        while T >= 0 and len(nums2)>0:

            if i >=0 and nums1[i] > nums2[j]:
                nums1[T] = nums1[i]
                nums1[i] = 0
                i-=1
            elif j>= 0:
                nums1[T] = nums2[j] 
                j-=1
            
            T-=1
            print(nums1)
        



        
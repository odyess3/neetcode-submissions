class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:

        ar1 = []

        for i in range(len(arr)):
            ar1.append(-1)

        max1 = -1
        
        for i in range(len(arr)-2, -1, -1):

            max1 = max(max1, arr[i+1])

            ar1[i] = max1
        
        

        return ar1


"""

start at the right go left

make a [0][0][0][0][0]


"""
        
        
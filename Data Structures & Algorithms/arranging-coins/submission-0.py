class Solution:
    def arrangeCoins(self, n: int) -> int:
        i = 0
        j = 0
        k = 1
        count = 0
        while i <= n:
            j = j + k
            i = i+j
            count +=1
            

        
        if i == n:
            return count
        
        return count -1




        # l = 0
        # r = n


        # while left <= right:
        #     mid = (l+r) // 2

        #     if target > mid:
        #         left = mid +1


        #         1   3   6   10   
        #           2    3  4
        #              1   1

                       


"""
#1 = 1

#
##3 = 2

#
##
###6 = 3

#
##
###
####10 = 4

#
##
###
####
#####15 = 5
"""
        
class Solution:
    def mySqrt(self, x: int) -> int:

        l = 0
        r = x
        ans = 0


        while l <= r:
            mid = (l+r) // 2

            if mid*mid > x:
                r = mid - 1
            
            elif mid*mid < x:
                l = mid + 1
                ans =  mid
            
            else:
                return mid
        
        return ans



"""
0   6  13
0   2   5
3   4   5
3   3   3
4      
 
"""
        
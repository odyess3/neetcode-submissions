class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        
        l =0
        r = len(s)-1

        while l <= r:
            temp = s[l:l+1]
            s[l:l+1] = s[r:r+1]
            s[r:r+1] = temp

            l+=1
            r-=1


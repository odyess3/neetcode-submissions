class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """

        l =0
        r = len(s)-1

        while l <= r:
            s[l:l+1], s[r:r+1] = s[r:r+1], s[l:l+1]
            l+=1
            r-=1
        







"""

l and r
l = r

"""
class Solution:
    def isPalindrome(self, s: str) -> bool:

        l = 0
        r = len(s)-1

        while l < r:
            while l < r and s[l:l+1].isalnum() == False:
                l+=1
            
            while l < r and s[r:r+1].isalnum() == False:
                r-=1
            
            if s[l:l+1].lower() != s[r:r+1].lower():
                return False
            

            l+=1
            r-=1
            

        
        return True

            

        
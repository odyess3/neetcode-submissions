class Solution:
    def isPalindrome(self, s: str) -> bool:

        l = 0
        r = len(s)-1


        while l < r:

            while l<r and s[l].isalnum() == False:
                l+=1
            
            while l<r and s[r].isalnum() == False:
                r-=1


            if s[l].lower() != s[r].lower():
                return False
            
            l+=1
            r-=1
        



        return True
    
    def alphanum(self, c:str) -> bool:
        return (ord("A") <= ord(c) <= ord("Z") or
                ord("a") <= ord(c) <= ord("z") or
                ord("0") <= ord(c) <= ord("9"))
        
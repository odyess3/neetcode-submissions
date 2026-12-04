class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:

        w1 = 0


        for w2 in range(len(t)):

            if len(s)>0 and s[w1] == t[w2]:
                w1+=1
            
            if w1 == len(s):
                return True
            
        
        
        
        return False






        
        
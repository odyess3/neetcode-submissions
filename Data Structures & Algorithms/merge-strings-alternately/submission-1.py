class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        string3 = []
        current = 0
        i ,j = 0, 0


        while i < len(word1) or j < len(word2):

            if i < len(word1):
                string3.append(word1[i])
            
            if j < len(word2):
                string3.append(word2[j])
            i+=1
            j+=1
        
        return "".join(string3)




                
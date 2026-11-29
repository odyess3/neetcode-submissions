class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        string3 = []
        i ,j = 0, 0


        while i < len(word1) and j < len(word2):

            
            string3.append(word1[i])
            string3.append(word2[j])
            i+=1
            j+=1
        string3.append(word1[i:])
        string3.append(word2[j:])
        
        return "".join(string3)




                
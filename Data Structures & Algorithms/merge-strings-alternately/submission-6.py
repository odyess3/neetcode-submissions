class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        list1 = []
        i=0
        j=0

        while i < len(word1) and j < len(word2):

            list1.append(word1[i])
            list1.append(word2[j])
            i+=1
            j+=1

        list1.append(word1[i:])
        list1.append(word2[j:])

        return "".join(list1)      
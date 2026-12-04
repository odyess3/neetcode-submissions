class Solution:
    def countPrefixSuffixPairs(self, words: List[str]) -> int:

        count = 0

        for i in range(len(words)):
            word = words[i]
            for j in range(i+1, len(words)):
                word2 = words[j]
                

                if word <= word2 and word == word2[:len(word)] and word == word2[-len(word):]:
                    print(f"{word}   {word2}")
                    count+=1
        

        return count

                


        
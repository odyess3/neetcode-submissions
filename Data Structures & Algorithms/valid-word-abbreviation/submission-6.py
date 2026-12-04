class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:

        i = 0
        j = 0

        while i < len(word) and j < len(abbr):
            num = 0
            
            if word[i] == abbr[j]:
                i+=1
                j+=1
            
            elif abbr[j].isdigit():
                j2 = j
                while j < len(abbr) and abbr[j].isdigit():
                    j+=1
                
                if abbr[j2] == "0":
                    return False

                num = int(abbr[j2:j])
                i+=num
                       
            else:
                return False
        
        print(i)
        
        if i == len(word) and j == len(abbr) :
            return True
        
        return False

                
        
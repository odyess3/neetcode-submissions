class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        l = 0
        min1 = 23980932

        dict1 = {  "W":0,
                    "B": 0}


        for r in range(len(blocks)):

            if (r - l) >= k:
                dict1[blocks[l]] = dict1.get(blocks[l], 0) - 1 
                l +=1
            
            dict1[blocks[r]] = 1 + dict1.get(blocks[r], 0)

            if dict1["W"] + dict1["B"] == k:
                min1 = min(min1 , dict1["W"])
        
        return min1
            

            
        
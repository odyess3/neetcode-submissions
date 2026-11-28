class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        prefix = strs[0]
        length = len(strs[0])

        for i in range(len(strs)):

            while prefix[:length] not in (strs[i])[:length]:
                length -=1
        

        return prefix[:length]









"""
prefix = strs[0]
length = len(strs[0])

for i in range(len(strs)):

    while prefix[:length] not in (strs[i][:length]):
        length -=1

return prefix[:length]

"""
        
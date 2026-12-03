class Solution:
    def isValid(self, s: str) -> bool:

        dict1 = {")" : "(",
                "}" : "{",
                "]" : "["}
        

        stack = []


        for i in range(len(s)):

            if stack and s[i] == "}" and stack[-1] == "{":
                stack.pop()
            
            elif stack and s[i] == "]" and stack[-1] == "[":
                stack.pop()
            
            elif stack and s[i] == ")" and stack[-1] == "(":
                stack.pop()
            
            else:
                stack.append(s[i])
        
        if len(stack) > 0:
            return False
        
        else:
            return True
            
        
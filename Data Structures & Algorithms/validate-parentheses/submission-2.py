class Solution:
    def isValid(self, s: str) -> bool:
        """
        We can keep track of opening brackets in stack
        we check ifit is aopening bracket, we add it to the stack.
        if nto opening bracket we check if it is a closing bracket for the stack last elemtn. 
        if not return false. if yes pop the stack
        but we need to do a for loop it wouldnt work because we need to keep doing it stil stakc is mepty

        """
        stack = []
        pairs = {")":'(', "}": "{", "]": "["}
        for char in s:
            if char in "({[":
                stack.append(char)
            else: 
                if stack and char in pairs and pairs[char] == stack[-1]:
                    stack.pop()
                else: 
                    return False

        return not stack
class Solution:
    def decodeString(self, s: str) -> str:
    
        """use a stack , for i in range len s , if char is diff than a closing bracket  we keep appending to the stack until  we hit a closing one ,  we start poping to a substring while we still dindt hit a opening bracket while s[-1]!= "[" , once we hit an opening bracket we pop it and start poping while the top of stack is a digit,,  to find the digit than we append to the stakck the substring * Digit 
     Time Complexity: O(Output Size + N * D)
            - N = length of input string s, D = max nesting depth of brackets
            - Output Size = length of the final decoded string
        Space Complexity: O(Output Size + N)
            - Stack stores unprocessed characters and intermediate decoded strings """

        stack = []
        for i in range(len(s)):
            if s[i] != "]":
                stack.append(s[i])
            else:
                sub = ""
                while stack[-1] != "[":
                    sub = stack.pop() + sub

                # pop the "["
                stack.pop()

                k = ""
                while stack and stack[-1].isdigit():
                    k = stack.pop() + k

                stack.append((int(k) if k else 1) * sub)

        return "".join(stack)
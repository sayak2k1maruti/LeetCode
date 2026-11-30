class Solution:
    def calculate(self, s: str) -> int:
        ans = 0
        sign = 1
        num = 0
        stack = []
        for ch in s:
            if ch == ' ':
                continue
            elif ch.isdigit():
                num = num*10 + int(ch)
            elif ch in '+-':
                ans += sign * num
                num = 0
                sign = -1 if ch=='-' else 1
            elif ch == '(':
                stack.append(ans)          
                stack.append(sign)         
                ans= 0
                sign = 1
                num = 0
            elif ch == ')':
                ans += sign * num
                ans *= stack.pop()         
                ans += stack.pop()         
                num = 0

        ans += num*sign
        return ans
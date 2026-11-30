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
            elif ch == '+':
                ans += sign * num
                sign = 1
                num = 0
            elif ch == '-':
                ans += sign * num
                sign = -1
                num = 0
            elif ch == '(':
                ans += sign*num
                stack.append(ans)          # outer result
                stack.append(sign)         # sign in front of '('
                ans= 0
                num = 0
                sign = 1
            elif ch == ')':
                ans += sign * num
                ans *= stack.pop()         # apply outer sign
                ans += stack.pop()         # add outer result back
                num = 0

        ans += num*sign
        return ans
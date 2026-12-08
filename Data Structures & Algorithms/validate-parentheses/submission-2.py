class Solution:
    def isValid(self, s: str) -> bool:
        stack = deque()
        opening = ['[', '{', '(']
        map = {']' : '[', '}' : '{', ')' :'('}

        for c in s:
            if c in opening:
                stack.append(c)
            else:
                if len(stack) == 0 or map[c] != stack.pop():
                    return False
        return True if len(stack) == 0 else False
        

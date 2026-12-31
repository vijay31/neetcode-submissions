class Solution:
    def minOperations(self, logs: List[str]) -> int:
        stack = deque()

        for op in logs:
            if op == "../":
                if stack:
                    stack.pop()
            elif op == "./":
                pass
            else:
                stack.append(op)
        
        return len(stack)
class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        result = []

        def dp(previousRow: list):
            length = len(previousRow)
            previousRow = [0] + previousRow +[0]

            res = []

            for i in range(length+1):
                res.append(previousRow[i] + previousRow[i+1])
            return res
        
        for i in range(numRows):
            if i == 0:
                result.append([1])
            else:
                result.append(dp(result[-1]))
        
        return result
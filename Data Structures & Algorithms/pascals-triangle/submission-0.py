class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        result = []

        def dp(previousRow: list):
            length = len(previousRow)

            res = []

            for i in range(length+1):
                if i == 0 or i == length:
                    res.append(previousRow[0])
                else:
                    res.append(previousRow[i-1] + previousRow[i])
            return res
        
        for i in range(numRows):
            if i == 0:
                result.append([1])
            else:
                result.append(dp(result[-1]))
        
        return result
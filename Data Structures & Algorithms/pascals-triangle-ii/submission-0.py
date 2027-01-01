class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        r = rowIndex + 1
        result = [1]

        def dp(previousRow):
            res = []
            p = [0] + previousRow + [0]
            for i in range(len(p)-1):
                res.append(p[i] + p[i+1])
            return res
        
        for i in range(1, rowIndex+1):
            result = dp(result)
        
        return result

            
        
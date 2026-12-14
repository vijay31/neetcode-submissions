class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        pacific, atlantic = set(), set()
        result = []

        def dfs(r, c, visit, prevHeight):
            if( 
                r< 0 or r >= ROWS or 
                c < 0 or c >= COLS or 
                (r,c) in visit or 
                heights[r][c] < prevHeight
                ):
                    return
            visit.add((r, c))
            dfs(r-1, c, visit, heights[r][c])
            dfs(r+1, c, visit, heights[r][c])
            dfs(r, c-1, visit, heights[r][c])
            dfs(r, c+1, visit, heights[r][c])

        for c in range(COLS):
            dfs(0, c, pacific, 0)
            dfs(ROWS-1, c, atlantic, 0)
        
        for r in range(ROWS):
            dfs(r, 0, pacific, 0)
            
            dfs(r, COLS-1, atlantic, 0)
        
        for row, col in pacific:
            if (row, col) in atlantic:
                result.append([row, col])
        
        return result












            



            


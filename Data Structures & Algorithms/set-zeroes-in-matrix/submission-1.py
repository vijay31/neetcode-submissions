class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        visited = set()

        ROWS = len(matrix)
        COLS = len(matrix[0])

        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) not in visited and matrix[r][c] == 0:
                    for i in range(ROWS):
                        if matrix[i][c] != 0:
                            visited.add((i, c))
                            matrix[i][c] = 0
                    for j in range(COLS):
                        if matrix[r][j] != 0:
                            visited.add((r, j))
                            matrix[r][j] = 0
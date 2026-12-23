class TrieNode:
    children: dict
    endOfWord: bool

    def __init__(self) -> None:
        self.endOfWord = False
        self.children = {}
    
    def addWord(self, word : str):
        current = self
        for c in word:
            if c not in current.children:
                current.children[c] = TrieNode()
            current = current.children[c]
        current.endOfWord = True



class Solution:
    root: TrieNode

    def __init__(self) -> None:
        self.root = TrieNode()

    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        
        for word in words:
            root.addWord(word)
        
        visited = set()
        result = set()


        def dfs(i, j, node, word):
            if (i < 0 or j < 0 or i >= len(board) or j >= len(board[0])
                or (i,j) in visited or board[i][j] not in node.children
            ):
                return

            visited.add((i,j))

            node = node.children[board[i][j]]
            word += board[i][j]

            if node.endOfWord:
                result.add(word)

            dfs(i+1, j, node, word)
            dfs(i-1, j, node, word)
            dfs(i, j+1, node, word)
            dfs(i, j-1, node, word)

            visited.remove((i,j))
        
        
        for i in range(len(board)):
            for j in range(len(board[0])):
                dfs(i,j, root, "")
        
        return list(result)









class TrieNode:
    
    endOfString : bool
    children : dict

    def __init__(self):
        self.endOfString = False
        self.children = {}


class PrefixTree:
    root : TrieNode

    def __init__(self):
        self.root = TrieNode()


    def insert(self, word: str) -> None:
        current = self.root
        for c in word:
            if c not in current.children:
                current.children[c] = TrieNode()
            current = current.children[c]
        current.endOfString = True


    def search(self, word: str) -> bool:
        current = self.root
        for c in word:
            if not c in current.children:
                return False
            current = current.children[c]
        if current.endOfString:
            return True
        else:
            return False

        

    def startsWith(self, prefix: str) -> bool:
        current = self.root
        for c in prefix:
            if not c in current.children:
                return False
            current = current.children[c]
        return True
        
        
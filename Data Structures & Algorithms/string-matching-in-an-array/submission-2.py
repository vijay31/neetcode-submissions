class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        words = sorted(words, key=lambda x: len(x))
        
        result = set()
        for i in range(len(words)):
            for j in range(i+1, len(words)):
                if words[i] in words[j] and i != j:
                    result.add(words[i])
        
        return list(result)

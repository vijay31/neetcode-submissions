from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)
        for word in strs:
            newWord = "".join(sorted(word))
            result[newWord].append(word)
        return list(result.values())

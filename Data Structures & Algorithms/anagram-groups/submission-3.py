from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramMap = defaultdict(list)
        print(anagramMap)
        result = []

        for word in strs:
            anagram = [0]*26
            for i in range(len(word)):
                index = (ord(word[i])-ord('a'))
                anagram[index] += 1
            anagramMap[tuple(anagram)].append(word)  

        return list(anagramMap.values())
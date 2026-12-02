from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramMap = defaultdict(list)
        print(anagramMap)
        result = []

        for word in strs:
            anagram = ["0"]*26
            for i in range(len(word)):
                index = (ord(word[i])-97)
                anagram[index] = str(int(anagram[index])+1)
            anagramHash = "-".join(anagram)
            anagramMap[anagramHash].append(word)       

        for key, value in anagramMap.items():
            result.append(value)
        return result
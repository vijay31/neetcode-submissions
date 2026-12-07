class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        length = 0
        alreadyVisited = defaultdict()
        left = 0

        for i in range(len(s)):
            if s[i] not in alreadyVisited:
                alreadyVisited[s[i]] = i
            else:
                left = max(left, alreadyVisited[s[i]] + 1)            
                alreadyVisited[s[i]] = i
            length = max(length, i - left+1)
        return length
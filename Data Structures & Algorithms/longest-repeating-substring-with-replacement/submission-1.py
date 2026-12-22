class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        frequencyMap = defaultdict(int)

        l = r = 0
        result = 0
        maxFrequency = 0

        while r < len(s):
            frequencyMap[s[r]] += 1

            maxFrequency = max(maxFrequency, frequencyMap[s[r]])

            while (r - l +1) - maxFrequency > k:
                frequencyMap[s[l]] -= 1
                l += 1

            result = max(result, (r - l +1))
            r += 1
        
        return result



        

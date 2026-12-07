class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashset = set()
        length = 0

        for n in nums:
            hashset.add(n)
        
        for i in hashset:
            if i-1 not in hashset:
                seq = i
                curLength = 1
                while seq+1 in hashset:
                    curLength += 1
                    seq += 1
                length = max(length, curLength)
        return length
                
            
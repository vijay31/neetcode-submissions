class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s = s.rstrip()
        w = s.split(" ")
        return len(w[-1])
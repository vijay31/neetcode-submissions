class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        strs = sorted(strs, key=lambda x: len(x))
        prefix = strs[0]

        def isPrefix(s):
            for i in range(len(strs)):
                if not strs[i].startswith(prefix):
                    return False
            return True
                    

        while not isPrefix(prefix):
            prefix = prefix[:-1]

        return prefix




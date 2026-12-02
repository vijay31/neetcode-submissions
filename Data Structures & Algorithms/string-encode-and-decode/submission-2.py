import re
class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for word in strs:
            result = result + "#" + str(len(word)) + "#" + word
        return result

    def decode(self, s: str) -> List[str]:
        result = re.split("#\\d+#", s)
        result.remove("")
        return result


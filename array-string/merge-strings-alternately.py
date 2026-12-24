class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        long = word1
        if len(word2) > len(word1):
            long = word2
        res = ""
        for i, j in enumerate(long):
            if i < len(word1):
                res += word1[i]
            if i < len(word2):
                res += word2[i]
        return res
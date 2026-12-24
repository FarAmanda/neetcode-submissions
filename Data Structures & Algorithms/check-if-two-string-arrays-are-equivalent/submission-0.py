class Solution:
    def arrayStringsAreEqual(self, word1: List[str], word2: List[str]) -> bool:
        t = "".join(word1)
        s = "".join(word2)

        return t == s
        

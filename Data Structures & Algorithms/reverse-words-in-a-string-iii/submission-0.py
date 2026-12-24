class Solution:
    def reverseWords(self, s: str) -> str:
        l, r = 0, 0
        res = s.split()
        i = 0
        for x in res:
            res[i] = x[::-1]
            i+= 1
        print(res)
        return " ".join(res)
class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:

        res = []
        p = 0
        j = 0

        
        while p < len(s):
            if j < len(spaces) and p == spaces[j]:
                res.append(" ")
                j += 1
            res.append(s[p]) 
            p+= 1


        return "".join(res)
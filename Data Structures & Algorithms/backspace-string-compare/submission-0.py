class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        l = []
        r = []

        for i in s:
            if i == "#":
                if l:
                    l.pop()
            else:
                l.append(i)


        for x in t:
            if x == "#":
                if r:
                    r.pop()
            else:
                r.append(x)


        return str(r) == str(l)
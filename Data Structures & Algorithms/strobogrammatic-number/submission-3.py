class Solution:
    def isStrobogrammatic(self, num: str) -> bool:
        d = {
            '0' : '0', '1' : '1', '2' : 'x', '3' : 'x', '4' : 'x',
            '5' : 'x', '6' : '9', '7' : 'x', '8' : '8', '9' : '6'}

        l = 0
        r = len(num) - 1

        print(d)
        while l <= r:
            n = num[l]


            if d[n] == num[r]:
                l += 1
                r -= 1

            else:
                return False


        return True
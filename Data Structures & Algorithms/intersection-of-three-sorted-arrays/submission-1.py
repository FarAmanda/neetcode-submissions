## Traversal: 
# As the arrays are in strict increasing order
# if any pointer indicie is smaller than the other, they should be incremented until it is exhausted or until a match is found
# if and when a match is found we can append to an array the repeated values

# The current attempt runs into an issue 
class Solution:
    def arraysIntersection(self, arr1: List[int], arr2: List[int], arr3: List[int]) -> List[int]:
        d = {}

        res = []


        i = 0

        for x in arr1:
            d[x] = d.get(x, 0) +1

        for y in arr2:
            d[y] = d.get(y, 0) +1

        for z in arr3:
            d[z] = d.get(z, 0) +1


        for i in d.keys():
            if d[i] == 3:
                res.append(i)

        return res

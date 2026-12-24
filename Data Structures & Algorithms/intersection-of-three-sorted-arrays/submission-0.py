## Traversal: 
# As the arrays are in strict increasing order
# if any pointer indicie is smaller than the other, they should be incremented until it is exhausted or until a match is found
# if and when a match is found we can append to an array the repeated values

# The current attempt runs into an issue 
class Solution:
    def arraysIntersection(self, arr1: List[int], arr2: List[int], arr3: List[int]) -> List[int]:
        res = []
        p1, p2, p3 = 0, 0, 0

        while p1 < len(arr1) and p2 < len(arr2) and p3 < len(arr3):
            if arr1[p1] == arr2[p2] and arr1[p1] == arr3[p3]:
                res.append(arr1[p1])
                p1 += 1
                p2 += 1
                p3 += 1
            
            elif arr1[p1] < arr2[p2] or arr1[p1] < arr3[p3]:
                p1 += 1

            elif arr2[p2] < arr1[p1] or arr2[p2] < arr3[p3]:
                p2 += 1

            elif arr3[p3] < arr1[p1] or arr3[p3] < arr2[p2]:
                p3 += 1


        return res
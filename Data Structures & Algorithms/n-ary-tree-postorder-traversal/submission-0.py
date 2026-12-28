"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def postorder(self, root: 'Node') -> List[int]:
        res = []
        if root is None:
            return []

        for c in root.children:
            res.extend(self.postorder(c))

        res.append(root.val)
        return res
        
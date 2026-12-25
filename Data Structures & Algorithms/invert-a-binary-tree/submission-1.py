# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right



## Tbh I wouldnt call this inverting, I'd call it flipping
## my idea is, we make a helper function called flip, where we pass left, as right, and right as left




class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return

        tmp = root.left
        root.left = root.right
        root.right = tmp



        self.invertTree(root.left)
        self.invertTree(root.right)



        return root
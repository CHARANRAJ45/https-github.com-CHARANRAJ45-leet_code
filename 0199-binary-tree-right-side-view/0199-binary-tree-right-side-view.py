# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rev_post_order(self,node,level):
        if node is None:
            return
        if len(self.ans)==level:
            self.ans.append(node.val)
        if node.right:
            self.rev_post_order(node.right,level+1)
        if node.left:
            self.rev_post_order(node.left,level+1)



    def rightSideView(self, root: TreeNode | None) -> list[int]:
        self.ans=[]
        self.rev_post_order(root,0)
        return self.ans
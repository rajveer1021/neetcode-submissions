class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

        # Both nodes are empty
        if not p and not q:
            return True

        # Only one node is empty
        if not p or not q:
            return False

        # Compare node values
        if p.val != q.val:
            return False

        left_tree = self.isSameTree(p.left, q.left)
        right_tree = self.isSameTree(p.right, q.right)

        return left_tree and right_tree
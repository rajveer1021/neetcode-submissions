class Solution:
    def height(self, root):
        if root is None:
            return 0

        left_tree = self.height(root.left)
        right_tree = self.height(root.right)

        return max(left_tree, right_tree) + 1

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return True

        left_subtree = self.height(root.left)
        right_subtree = self.height(root.right)

        if abs(left_subtree - right_subtree) > 1:
            return False

        return (
            self.isBalanced(root.left) and
            self.isBalanced(root.right)
        )
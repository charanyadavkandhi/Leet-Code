from collections import deque

class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        p = deque(preorder)
        n = len(preorder)
        lookup = {val: i for i, val in enumerate(inorder)}

        def rec(start, end):
            if start > end:
                return None

            cand = p.popleft()
            root = TreeNode(cand)
            middle = lookup[cand]

            root.left = rec(start, middle - 1)
            root.right = rec(middle + 1, end)

            return root

        return rec(0, n - 1)
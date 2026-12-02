# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # self.count = 0

        # def good_node(node, maxval):
        #     if node is None:
        #         return None
        #     if node.val >= maxval:
        #         self.count+=1
        #         maxval = max(maxval,node.val)
        #     good_node(node.left,maxval)
        #     good_node(node.right,maxval)
        # good_node(root, root.val)
        # return self.count
        count = 0
        queue = deque()

        queue.append((root,-float('inf')))

        while queue:
            node, maxval = queue.popleft()
            if node.val>=maxval:
                count+=1
                maxval = max(maxval,node.val)
            if node.left:
                queue.append((node.left,maxval))
            if node.right:
                queue.append((node.right,maxval))
        return count



















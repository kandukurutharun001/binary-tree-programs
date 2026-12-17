class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def largestBST(root):
    if root is None:
        return 0

    def check(node):
        if node is None:
            return (True, 0, float('inf'), float('-inf'))

        l, ls, lmin, lmax = check(node.left)
        r, rs, rmin, rmax = check(node.right)

        if l and r and lmax < node.val < rmin:
            size = ls + rs + 1
            return (True, size, min(lmin, node.val), max(rmax, node.val))

        return (False, max(ls, rs), 0, 0)

    return check(root)[1]


root = Node(50)
root.left = Node(30)
root.right = Node(60)

root.left.left = Node(5)
root.left.right = Node(20)

root.right.left = Node(45)
root.right.right = Node(70)

print("Largest BST size:", largestBST(root))

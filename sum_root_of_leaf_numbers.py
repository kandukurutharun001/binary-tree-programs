class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def build():
    val = int(input("Enter value (-1 for no node): "))

    if val == -1:
        return None

    node = Node(val)
    node.left = build()
    node.right = build()

    return node

def total(root, num=0):
    if root is None:
        return 0

    num = num * 10 + root.val

    if root.left is None and root.right is None:
        return num

    return total(root.left, num) + total(root.right, num)


root = build()
print("Sum of root to leaf:", total(root))
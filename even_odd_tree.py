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

def even_odd(root):
    queue = [root]
    level = 0

    while queue:
        size = len(queue)
        prev = None

        for i in range(size):
            node = queue.pop(0)
            val = node.val

            if level % 2 == 0:
                if val % 2 == 0 or (prev is not None and val <= prev):
                    return False
            else:
                if val % 2 != 0 or (prev is not None and val >= prev):
                    return False

            prev = val

            if node.left:
                queue.append(node.left)

            if node.right:
                queue.append(node.right)

        level += 1

    return True

root = build()

if even_odd(root):
    print("Even Odd Tree: True")
else:
    print("Even Odd Tree: False")
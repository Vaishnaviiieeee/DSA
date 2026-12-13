
class Node:
    def __init__(self, data):
        self.left = None
        self.data = data
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert a new node
    def insert(self, data):
        new_node = Node(data)

        if self.root is None:
            self.root = new_node
            return

        temp = self.root

        while True:
            if data < temp.data:
                if temp.left is None:
                    temp.left = new_node
                    break
                temp = temp.left

            else:
                if temp.right is None:
                    temp.right = new_node
                    break
                temp = temp.right

    # Search an element
    def search(self, data):
        temp = self.root

        while temp is not None:
            if temp.data == data:
                return True
            elif data < temp.data:
                temp = temp.left
            else:
                temp = temp.right

        return False

    # Find minimum value
    def find_min(self, root):
        while root.left is not None:
            root = root.left
        return root

    # Delete a node
    def delete(self, root, data):
        if root is None:
            return None

        if data < root.data:
            root.left = self.delete(root.left, data)

        elif data > root.data:
            root.right = self.delete(root.right, data)

        else:
            if root.left is None:
                return root.right

            elif root.right is None:
                return root.left

            temp = self.find_min(root.right)
            root.data = temp.data
            root.right = self.delete(root.right, temp.data)

        return root

    # Inorder traversal
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)


# Main program
tree = BST()

tree.insert(50)
tree.insert(30)
tree.insert(70)
tree.insert(20)
tree.insert(40)
tree.insert(60)
tree.insert(80)

print("Inorder Traversal:")
tree.inorder(tree.root)

print("\nSearch 40:", tree.search(40))

tree.root = tree.delete(tree.root, 30)

print("After Deletion:")
tree.inorder(tree.root)

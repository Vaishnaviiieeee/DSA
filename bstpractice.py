
# class Node:
#     def __init__(self, data):
#         self.left = None
#         self.data = data
#         self.right = None


# class BST:
#     def __init__(self):
#         self.root = None

#     # Insert a new node
#     def insert(self, data):
#         new_node = Node(data)

#         if self.root is None:
#             self.root = new_node
#             return

#         temp = self.root

#         while True:
#             if data < temp.data:
#                 if temp.left is None:
#                     temp.left = new_node
#                     break
#                 temp = temp.left

#             else:
#                 if temp.right is None:
#                     temp.right = new_node
#                     break
#                 temp = temp.right

#     # Search an element
#     def search(self, data):
#         temp = self.root

#         while temp is not None:
#             if temp.data == data:
#                 return True
#             elif data < temp.data:
#                 temp = temp.left
#             else:
#                 temp = temp.right

#         return False

#     # Find minimum value
#     def find_min(self, root):
#         while root.left is not None:
#             root = root.left
#         return root

#     # Delete a node
#     def delete(self, root, data):
#         if root is None:
#             return None

#         if data < root.data:
#             root.left = self.delete(root.left, data)

#         elif data > root.data:
#             root.right = self.delete(root.right, data)

#         else:
#             if root.left is None:
#                 return root.right

#             elif root.right is None:
#                 return root.left

#             temp = self.find_min(root.right)
#             root.data = temp.data
#             root.right = self.delete(root.right, temp.data)

#         return root

#     # Inorder traversal
#     def inorder(self, root):
#         if root:
#             self.inorder(root.left)
#             print(root.data, end=" ")
#             self.inorder(root.right)


# # Main program
# tree = BST()

# tree.insert(50)
# tree.insert(30)
# tree.insert(70)
# tree.insert(20)
# tree.insert(40)
# tree.insert(60)
# tree.insert(80)

# print("Inorder Traversal:")
# tree.inorder(tree.root)

# print("\nSearch 40:", tree.search(40))

# tree.root = tree.delete(tree.root, 30)

# print("After Deletion:")
# tree.inorder(tree.root)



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
            print("Node inserted successfully!")
            return

        temp = self.root

        while True:
            if data < temp.data:
                if temp.left is None:
                    temp.left = new_node
                    print("Node inserted successfully!")
                    return
                temp = temp.left

            elif data > temp.data:
                if temp.right is None:
                    temp.right = new_node
                    print("Node inserted successfully!")
                    return
                temp = temp.right

            else:
                print("Duplicate values are not allowed!")
                return

    # Search an element
    def search(self, data):
        temp = self.root

        while temp is not None:
            if temp.data == data:
                print("Element found!")
                return True

            elif data < temp.data:
                temp = temp.left

            else:
                temp = temp.right

        print("Element not found!")
        return False

    # Inorder Traversal
    def inorder(self, root):
        if root is not None:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

    # Preorder Traversal
    def preorder(self, root):
        if root is not None:
            print(root.data, end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

    # Postorder Traversal
    def postorder(self, root):
        if root is not None:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.data, end=" ")

    # Find minimum value
    def find_min(self, root):
        if root is None:
            return None

        while root.left is not None:
            root = root.left

        return root.data

    # Find maximum value
    def find_max(self, root):
        if root is None:
            return None

        while root.right is not None:
            root = root.right

        return root.data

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

            temp = root.right

            while temp.left is not None:
                temp = temp.left

            root.data = temp.data
            root.right = self.delete(root.right, temp.data)

        return root

    # Count total nodes
    def count_nodes(self, root):
        if root is None:
            return 0

        return (1 + self.count_nodes(root.left)
                + self.count_nodes(root.right))

    # Count leaf nodes
    def count_leaf_nodes(self, root):
        if root is None:
            return 0

        if root.left is None and root.right is None:
            return 1

        return (self.count_leaf_nodes(root.left)
                + self.count_leaf_nodes(root.right))

    # Calculate height of tree
    def height(self, root):
        if root is None:
            return 0

        left_height = self.height(root.left)
        right_height = self.height(root.right)

        return 1 + max(left_height, right_height)

    # Display tree
    def display(self):
        if self.root is None:
            print("Tree is empty!")
        else:
            print("\nInorder Traversal:")
            self.inorder(self.root)
            print()


# Main Program
tree = BST()

while True:

    print("\n========== BST MENU ==========")
    print("1. Insert Node")
    print("2. Search Node")
    print("3. Delete Node")
    print("4. Inorder Traversal")
    print("5. Preorder Traversal")
    print("6. Postorder Traversal")
    print("7. Find Minimum Value")
    print("8. Find Maximum Value")
    print("9. Count Total Nodes")
    print("10. Count Leaf Nodes")
    print("11. Find Height of Tree")
    print("12. Display Tree")
    print("13. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        data = int(input("Enter value to insert: "))
        tree.insert(data)

    elif choice == '2':
        data = int(input("Enter value to search: "))
        tree.search(data)

    elif choice == '3':
        data = int(input("Enter value to delete: "))

        if tree.search(data):
            tree.root = tree.delete(tree.root, data)
            print("Node deleted successfully!")

    elif choice == '4':
        print("Inorder:")
        tree.inorder(tree.root)
        print()

    elif choice == '5':
        print("Preorder:")
        tree.preorder(tree.root)
        print()

    elif choice == '6':
        print("Postorder:")
        tree.postorder(tree.root)
        print()

    elif choice == '7':
        result = tree.find_min(tree.root)

        if result is None:
            print("Tree is empty!")
        else:
            print("Minimum value:", result)

    elif choice == '8':
        result = tree.find_max(tree.root)

        if result is None:
            print("Tree is empty!")
        else:
            print("Maximum value:", result)

    elif choice == '9':
        print("Total nodes:", tree.count_nodes(tree.root))

    elif choice == '10':
        print("Leaf nodes:", tree.count_leaf_nodes(tree.root))

    elif choice == '11':
        print("Height of tree:", tree.height(tree.root))

    elif choice == '12':
        tree.display()

    elif choice == '13':
        print("Thank you! Program ended.")
        break

    else:
        print("Invalid choice! Please try again.")

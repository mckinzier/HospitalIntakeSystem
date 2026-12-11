class DoctorNode:
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None


class DoctorTree:
    def __init__(self):
        self.root = None

    def insert(self, parent_name, doctor_name, side):
        if side != "left" and side != "right":
            return False

        parent = self.find(self.root, parent_name)

        if parent is None:
            return False

        if side == "left":
            if parent.left is None:
                parent.left = DoctorNode(doctor_name)
                return True

        if side == "right":
            if parent.right is None:
                parent.right = DoctorNode(doctor_name)
                return True

        return False

    def find(self, node, name):
        if node is None:
            return None

        if node.name == name:
            return node

        result = self.find(node.left, name)

        if result is not None:
            return result

        return self.find(node.right, name)

    def preorder(self, node):
        if node is None:
            return []

        result = [node.name]
        result += self.preorder(node.left)
        result += self.preorder(node.right)

        return result

    def inorder(self, node):
        if node is None:
            return []

        result = []
        result += self.inorder(node.left)
        result.append(node.name)
        result += self.inorder(node.right)

        return result

    def postorder(self, node):
        if node is None:
            return []

        result = []
        result += self.postorder(node.left)
        result += self.postorder(node.right)
        result.append(node.name)

        return result

# test tree
if __name__ == "__main__":
    tree = DoctorTree()

    tree.root = DoctorNode("Dr. Croft")

    tree.insert("Dr. Croft", "Dr. Goldsmith", "right")
    tree.insert("Dr. Croft", "Dr. Phan", "left")
    tree.insert("Dr. Phan", "Dr. Carson", "right")
    tree.insert("Dr. Phan", "Dr. Morgan", "left")

    print(tree.preorder(tree.root))
    print(tree.inorder(tree.root))
    print(tree.postorder(tree.root))

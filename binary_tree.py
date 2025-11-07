from collections import deque

class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self):
        self.root = None
    def insert(self, student):
        key = student.student_id
        if self.root is None:
            self.root = Node(key, student)
            return True
        cur = self.root
        while True:
            if key == cur.key:
                return False
            if key < cur.key:
                if cur.left is None:
                    cur.left = Node(key, student)
                    return True
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = Node(key, student)
                    return True
                cur = cur.right
    def _inorder(self, node, out):
        if node is None:
            return
        self._inorder(node.left, out)
        out.append(node.value)
        self._inorder(node.right, out)
    def inorder(self):
        out = []
        self._inorder(self.root, out)
        return out
    def _delete(self, node, key):
        if node is None:
            return None
        if key < node.key:
            node.left = self._delete(node.left, key)
            return node
        if key > node.key:
            node.right = self._delete(node.right, key)
            return node
        if node.left is None:
            return node.right
        if node.right is None:
            return node.left
        succ_parent = node
        succ = node.right
        while succ.left:
            succ_parent = succ
            succ = succ.left
        if succ_parent != node:
            succ_parent.left = succ.right
            succ.right = node.right
        succ.left = node.left
        return succ
    def delete(self, key):
        self.root = self._delete(self.root, key)
    def find_by_condition(self, predicate):
        res = []
        for s in self.inorder():
            if predicate(s):
                res.append(s)
        return res
    def delete_if(self, predicate):
        victims = [s.student_id for s in self.inorder() if predicate(s)]
        for k in victims:
            self.delete(k)
        return len(victims)
    def print_table_inorder(self):
        data = self.inorder()
        headers = ["ID", "Прізвище", "Ім'я", "Курс", "Дата народження"]
        widths = [10, 16, 16, 7, 16]
        line = " | ".join(h.ljust(w) for h, w in zip(headers, widths))
        sep = "-+-".join("-" * w for w in widths)
        print(line)
        print(sep)
        for s in data:
            row = s.as_row()
            row_fmt = [
                str(row[0]).ljust(widths[0]),
                str(row[1]).ljust(widths[1]),
                str(row[2]).ljust(widths[2]),
                str(row[3]).ljust(widths[3]),
                str(row[4]).ljust(widths[4]),
            ]
            print(" | ".join(row_fmt))
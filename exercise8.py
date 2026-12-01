#1
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        new_node = Node(value)

        if self.root is None:
            self.root = new_node
            return

        current = self.root

        while True:
            if value < current.val:
                if current.left is None:
                    current.left = new_node
                    break
                current = current.left
            else:
                if current.right is None:
                    current.right = new_node
                    break
                current = current.right

    def findMax(self):
        if self.root is None:
            return None

        current = self.root

        while current.right is not None:
            current = current.right

        return current.val


bst = BinarySearchTree()

bst.insert(5)
bst.insert(3)
bst.insert(7)
bst.insert(2)
bst.insert(4)
bst.insert(6)
bst.insert(8)

print("Greatest value:", bst.findMax())



#2
from collections import deque


class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.adjLists = [[] for _ in range(vertices)]
        self.visited = [False] * vertices

    def addEdge(self, src, dest):
        self.adjLists[src].append(dest)
        self.adjLists[dest].append(src) 

    def bfs(self, startVertex):

        queue = deque()

        self.visited[startVertex] = True

        queue.append(startVertex)

        while queue:

            vertex = queue.popleft()

            print(vertex, end=" ")

            for neighbor in self.adjLists[vertex]:

                if not self.visited[neighbor]:

                    self.visited[neighbor] = True

                    queue.append(neighbor)


graph = Graph(5)

graph.addEdge(0, 1)
graph.addEdge(0, 2)
graph.addEdge(1, 2)
graph.addEdge(2, 3)
graph.addEdge(2, 4)

print("BFS Traversal:")
graph.bfs(0)

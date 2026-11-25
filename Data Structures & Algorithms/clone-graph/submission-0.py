


class Solution:
    def __init__(self):
        self.dct = {}
        




    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return

        if node in self.dct:
            return self.dct[node]

        nodecp = Node()
        nodecp.val = node.val
        self.dct[node] = nodecp

        for neighbor in node.neighbors:
            clone = self.cloneGraph(neighbor)
            nodecp.neighbors.append(clone)

        return nodecp
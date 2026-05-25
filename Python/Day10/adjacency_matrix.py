class Graph:
    def __init__(self, vertices):
        self.V = vertices
        # Initialize a V x V matrix with 0s
        self.matrix = [[0 for _ in range(vertices)] for _ in range(vertices)]
        
    def add_edge(self, u, v):
        # Since it's an undirected graph, set both directions to 1
        self.matrix[u][v] = 1
        self.matrix[v][u] = 1  

    def display(self):
        # Displaying with spaces for a cleaner matrix view
        for row in self.matrix:
            print(" ".join(map(str, row)))

    def remove_edge(self, u, v):
        self.matrix[u][v] = 0
        self.matrix[v][u] = 0

# 1. Initialize graph with 4 vertices (A=0, B=1, C=2, D=3)
g = Graph(4)

# 2. Add edges to precisely replicate the image matrix
g.add_edge(0, 1)  # A - B
g.add_edge(0, 2)  # A - C
g.add_edge(1, 3)  # B - D
g.add_edge(2, 3)  # C - D

print("Adjacency Matrix:")
g.display()
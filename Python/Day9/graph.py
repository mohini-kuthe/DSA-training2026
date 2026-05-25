class Graph:
    def __init__(self):
        self.adjacency_list={}

    def addVertex(self,vertex):
        if vertex not in self.adjacency_list.keys():
            self.adjacency_list[vertex]=[]
            return True
        return False

    def add_edge(self,vertex1,vertex2):
        if vertex1 in self.adjacency_list.keys() and vertex2 in self.adjacency_list.keys():
            self.adjacency_list[vertex1].append(vertex2)
            return True
        return False

    # REMOVE VERTEX
    def remove_vertex(self,vertex):
        if vertex in self.adjacency_list.keys():

            # remove vertex from other lists
            for other_vertex in self.adjacency_list:
                if vertex in self.adjacency_list[other_vertex]:
                    self.adjacency_list[other_vertex].remove(vertex)

            # remove main vertex
            del self.adjacency_list[vertex]

            return True
        return False

    def print_graph(self):
        for vertex in self.adjacency_list:
            print(vertex,":",self.adjacency_list[vertex])

my_graph=Graph()

my_graph.addVertex("A")
my_graph.addVertex("B")
my_graph.addVertex("C")
my_graph.addVertex("D")
my_graph.addVertex("E")

my_graph.add_edge("A","B")
my_graph.add_edge("A","C")
my_graph.add_edge("A","D")

my_graph.add_edge("B","A")
my_graph.add_edge("B","E")

my_graph.add_edge("C","A")
my_graph.add_edge("C","D")

my_graph.add_edge("D","A")
my_graph.add_edge("D","C")
my_graph.add_edge("D","E")

my_graph.add_edge("E","B")
my_graph.add_edge("E","D")

print("Before Removing:")
my_graph.print_graph()

# REMOVE VERTEX
my_graph.remove_vertex("D")

print("\nAfter Removing D:")
my_graph.print_graph()

# ADD NEW VERTEX
my_graph.addVertex("F")

print("\nAfter Adding F:")
my_graph.print_graph()
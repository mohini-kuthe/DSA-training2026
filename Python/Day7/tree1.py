class Tree:

    def __init__(self, data):
        self.data = data
        self.child = []

    def __str__(self, level=0):

        result = " " * level + self.data + "\n"

        for i in self.child:
            result += i.__str__(level + 4)

        return result

    def addChild(self, obj):

        self.child.append(obj)

        print("Tree Node Added...........")


# Creating Nodes
N1 = Tree("N1")

N2 = Tree("N2")
N3 = Tree("N3")

N4 = Tree("N4")
N5 = Tree("N5")
N6 = Tree("N6")

N7 = Tree("N7")
N8 = Tree("N8")


# Adding Child Nodes
N1.addChild(N2)
N1.addChild(N3)

N2.addChild(N4)
N2.addChild(N5)

N3.addChild(N6)

N4.addChild(N7)
N4.addChild(N8)


# Printing Tree
print(N1)
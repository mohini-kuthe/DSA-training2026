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


rootNode = Tree("Drinks")

Hot = Tree("Hot")
Cold = Tree("Cold")

Tea = Tree("Tea")
Coffee = Tree("Coffee")

Alcoholic = Tree("Alcoholic")
NonAlcoholic = Tree("NonAlcoholic")


# Adding child nodes
rootNode.addChild(Hot)
rootNode.addChild(Cold)

Hot.addChild(Tea)
Hot.addChild(Coffee)

Cold.addChild(Alcoholic)
Cold.addChild(NonAlcoholic)


print(rootNode)
class BSTNode:
    def __init__(self,data):
        self.data=data;
        self.leftchild=None;
        self.rightchild=None;
    
def insertNode(rootNode,nodeValue):
    if rootNode.data==None:
        rootNode.data=nodeValue
    elif nodeValue<=rootNode.data:
        if rootNode.leftchild is None:
            rootNode.leftchild=BSTNode(nodeValue)
        else:
            insertNode(rootNode.leftchild,nodeValue)
    else:
        if rootNode.rightchild is None:
            rootNode.rightchild=BSTNode(nodeValue)
        else:
            insertNode(rootNode.rightchild,nodeValue)

def preOrderTraversal(rootNode):
    if not rootNode:
        return
    print(rootNode.data, end=" ")
    preOrderTraversal(rootNode.leftchild)
    preOrderTraversal(rootNode.rightchild)

def inOrderTraversal(rootNode):
    if not rootNode:
        return
    inOrderTraversal(rootNode.leftchild)
    print(rootNode.data, end=" ")
    inOrderTraversal(rootNode.rightchild)

def postOrderTraversal(rootNode):
    if not rootNode:
        return
    postOrderTraversal(rootNode.leftchild)
    postOrderTraversal(rootNode.rightchild)
    print(rootNode.data, end=" ")

def searchNode(rootNode,nodeValue):
    if rootNode is None:
        print("Value not found")
        return
    
    if rootNode.data==nodeValue:
        print("The value is found")
    
    elif nodeValue<rootNode.data:
        searchNode(rootNode.leftchild,nodeValue)
    
    else:
        searchNode(rootNode.rightchild,nodeValue)

newBST=BSTNode(None)

insertNode(newBST,70)
insertNode(newBST,50)
insertNode(newBST,90)
insertNode(newBST,30)
insertNode(newBST,60)
insertNode(newBST,80)
insertNode(newBST,100)
insertNode(newBST,20)
insertNode(newBST,40)
insertNode(newBST,10)

print("Preorder")
preOrderTraversal(newBST)

print()
print("Inorder")
inOrderTraversal(newBST)

print()
print("Postorder")
postOrderTraversal(newBST)

print()
searchNode(newBST,95)
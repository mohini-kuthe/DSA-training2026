class Node:
    def __init__(self, value=None):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        
class Stack:
    def __init__(self):
        self.LinkedList = LinkedList()

    def __str__(self):
        temp = self.LinkedList.head
        values = []
        while temp:
            values.append(str(temp.value))
            temp = temp.next
        return '\n'.join(values)

    def push(self, value):
        node = Node(value)
        node.next = self.LinkedList.head
        self.LinkedList.head = node

    def isEmpty(self):
        return self.LinkedList.head == None

    def pop(self):
        if self.isEmpty():
            return "Stack is empty"
        else:
            nodeValue = self.LinkedList.head.value
            self.LinkedList.head = self.LinkedList.head.next
            return nodeValue

    def peek(self):
        if self.isEmpty():
            return "Stack is empty"
        else:
            return self.LinkedList.head.value


customStack = Stack()

customStack.push(1)
customStack.push(2)
customStack.push(3)

print(customStack)

print("Display Top value")
print(customStack.peek())

print("Pop top element")
print(customStack.pop())

print("Now stack is")
print(customStack)

print("Display Top value")
print(customStack.peek())
import sys
class Queue:
    def __init__(self,size):
        self.myQueue=[]
        self.queueSize=size

    def isFull(self):
        if len(self.myQueue) == size:
            return True
        else:
            return False
        
    def enQueue(self,value):
        if self.isFull():
            print("Queue is Full")
        else:
            self.myQueue.append(value)

    def enQueue(self,value):
        if self.isEmpty():
            print("Queue is Empty")
        else:
            self.myQueue.pop(0)

    def peek(self):
        if self.isEmpty():
            print("Queue is Empty")
        else:
            print(self.myQueue[0])

    def deleteQueue(self):
        self.myQueue=None

size=int(input("Enter the size of Queue:"))
obj=Queue(size)
print("Stack has created:")
while True:
    print("1.Enqueue Operation")
    print("2.Display Queue")
    print("3.Delete Opearation")
    print("4.Peek Operation")
    print("5.Delete Queue")
    print("6.Exit")
    choice=int(input("Enter your choice:"))
    if choice == 1:
        value=int(input("Enter element to add:"))
        obj.enQueue()
    elif choice==2:
        obj.display()
    elif choice==3:
        obj.deQueue()
    elif choice==4:
        obj.peek()
    elif choice==5:
        obj.delQueue()
    elif choice==6:
        sys.exit()
    





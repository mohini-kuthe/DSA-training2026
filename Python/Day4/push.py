import sys

class Stack:
    def __init__(self, size):
        self.mystack = []
        self.size = size   # max limit

    def is_empty(self):
        return len(self.mystack) == 0

    def is_full(self):
        return len(self.mystack) == self.size

    def push(self, value):
        if self.is_full():
            print("Stack Overflow! Stack is Full")
        else:
            self.mystack.append(value)
            print("Element Pushed")

    def pop(self):
        if self.is_empty():
            print("Stack Underflow! Stack is Empty")
        else:
            removed_element = self.mystack.pop()
            print(f"Popped Element: {removed_element}")

    def peek(self):
        if self.is_empty():
            print("Stack is Empty (No top element)")
        else:
            print("Top Element:", self.mystack[-1])

    def delete_stack(self):
        self.mystack.clear()
        print("Stack Deleted Successfully")

    def display(self):
        print("Current Stack:", self.mystack)


# size input for stack
n = int(input("Enter stack size: "))
obj = Stack(n)

print("Stack has been created")

while True:
    print("\n--- Stack Menu ---")
    print("1. Push")
    print("2. Display")
    print("3. Pop")
    print("4. Peek")
    print("5. Delete Stack")
    print("6. Check Empty")
    print("7. Check Full")
    print("8. Exit")

    try:
        choice = int(input("Enter choice: "))

        if choice == 1:
            value = int(input("Enter value: "))
            obj.push(value)

        elif choice == 2:
            obj.display()

        elif choice == 3:
            obj.pop()

        elif choice == 4:
            obj.peek()

        elif choice == 5:
            obj.delete_stack()

        elif choice == 6:
            print("Stack Empty:", obj.is_empty())

        elif choice == 7:
            print("Stack Full:", obj.is_full())

        elif choice == 8:
            print("Exiting...")
            sys.exit(0)

        else:
            print("Invalid choice!")

    except ValueError:
        print("Enter valid integer input")
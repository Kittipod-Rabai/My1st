class Stack:

    def __init__(self):
        self.stack = []

    def push(self,item):
        self.stack.append(item)

    def pop(self):
        if self.is_empty():
            return "stack is empty"
        item = self.stack[len(self.stack) - 1]
        self.stack.remove(item)
        return item

    def peek(self):
        if self.is_empty():
            return "stack is empty"
        return self.stack[len(self.stack) - 1]

    def is_empty(self):
        return len(self.stack) == 0

    def size(self):
        return len(self.stack)

s = Stack()
s.push(1)
s.push(2)
s.push(3)
s.push(4)
s.push(5)

print("Size after push: ",s.size())
print("Top element:", s.peek())

print("Pop:", s.pop())
print("Pop:", s.pop())
print("Pop:", s.pop())
print("Pop:", s.pop())
print("Pop:", s.pop())

print("is empty:", s.is_empty())
print("Pop from empty:", s.pop())


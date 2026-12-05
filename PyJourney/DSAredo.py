class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    # 1. Push
    def push(self, item):
        self.items.append(item)

    # 2. Pop
    def pop(self):
        if self.is_empty():
            return "Stack is empty"
        return self.items.pop()

    # 3. Display
    def display(self):
        if self.is_empty():
            print("Stack is empty")
        else:
            print("Stack elements (top to bottom):", self.items[::-1])

# 4. Reverse String using Stack
def reverse_string_using_stack(input_string):
    stack = Stack()
    for char in input_string:
        stack.push(char)

    reversed_string = ""
    while not stack.is_empty():
        reversed_string += stack.pop()
    return reversed_string

my_stack = Stack()  
my_stack.push(10)
my_stack.push(20)
my_stack.push(30)

my_stack.display()
print("Popped:", my_stack.pop())
my_stack.display()

print("Reversed string:", reverse_string_using_stack("hello"))


class PriorityQueue:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    # 1. Enqueue a new process
    def enqueue(self, pid, name, priority):
        # Put priority FIRST so Python sorts by priority automatically
        self.items.append((priority, pid, name))
        self.items.sort()

    # 2. Dequeue highest-priority process (smallest priority number)
    def dequeue(self):
        if self.is_empty():
            return "No processes in queue"
        return self.items.pop(0)

    # 3. Display next process without removing it
    def display_next(self):
        if self.is_empty():
            print("Queue is empty")
        else:
            p = self.items[0]
            print(f"Next Process -> ID: {p[1]}, Name: {p[2]}, Priority: {p[0]}")

    # 4. Display all processes in priority order
    def display_all(self):
        if self.is_empty():
            print("Queue is empty")
        else:
            print("All Processes (in execution order):")
            for priority, pid, name in self.items:
                print(f"  Priority {priority}: {name} (ID: {pid})")

    # 5. Count total processes waiting
    def count(self):
        return len(self.items)


# --- Quick Test ---
pq = PriorityQueue()
pq.enqueue(101, "Chrome", 3)
pq.enqueue(102, "System Update", 1)
pq.enqueue(103, "Spotify", 2)

pq.display_all()
pq.display_next()
print("Executing:", pq.dequeue())
print("Remaining count:", pq.count())

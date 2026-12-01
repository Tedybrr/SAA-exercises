#1
def print_list(self):
    current = self.head

    while current is not None:
        print(current.data, end=" -> ")
        current = current.next

    print("None")



#2
def get_last_element(self):
    if self.head is None:
        return None

    current = self.head

    while current.next is not None:
        current = current.next

    return current.data



#3
def reverse(self):
    previous = None
    current = self.head

    while current is not None:
        next_node = current.next
        current.next = previous

        previous = current
        current = next_node

    self.head = previous



#4
class Stack:
    def __init__(self):
        self.arr = []

    def push(self, value):
        self.arr.append(value)

    def pop(self):
        if self.is_empty():
            return None

        return self.arr.pop()

    def is_empty(self):
        return len(self.arr) == 0


def reverse_array(arr):
    stack = Stack()

    # Push all elements onto the stack
    for element in arr:
        stack.push(element)

    # Pop elements back into the array
    for i in range(len(arr)):
        arr[i] = stack.pop()

    return arr


numbers = [1, 2, 3, 4, 5]

reverse_array(numbers)

print(numbers)

from collections import deque

print("=== 1. ARRAY (Python List) ===")
# Arrays store elements in contiguous memory locations, allowing O(1) index access.
temperatures = [28, 30, 32, 29, 27]
print(f"Initial Array: {temperatures}")
print(f"Access index 2 (O(1) time): {temperatures[2]}°C")
temperatures.append(31)  # Add to the end
print(f"After appending 31: {temperatures}\n")


print("=== 2. STACK (LIFO - Last-In, First-Out) ===")
# Stacks operate like a stack of plates: the last item pushed is the first popped.
browser_history = []
browser_history.append("google.com")     # Push
browser_history.append("github.com")     # Push
browser_history.append("stackoverflow.com") # Push
print(f"Current Stack: {browser_history}")

last_visited = browser_history.pop()     # Pop
print(f"Popped (Back button): {last_visited}")
print(f"Stack after pop: {browser_history}\n")


print("=== 3. QUEUE (FIFO - First-In, First-Out) ===")
# Queues operate like a waiting line: the first item added is the first removed.
print_queue = deque()
print_queue.append("Document_1.pdf")     # Enqueue
print_queue.append("Image_2.png")        # Enqueue
print_queue.append("Report_3.docx")      # Enqueue
print(f"Current Queue: {list(print_queue)}")

printing_now = print_queue.popleft()     # Dequeue (O(1) time using deque)
print(f"Dequeued (Printing): {printing_now}")
print(f"Queue after dequeue: {list(print_queue)}\n")


print("=== 4. TREE (Binary Search Tree) ===")
# Trees store data hierarchically. In a BST, left children < parent < right children.
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    return root

def inorder_traversal(root):
    # Visits Left -> Root -> Right (outputs BST values in sorted order)
    if root:
        inorder_traversal(root.left)
        print(root.value, end=" ")
        inorder_traversal(root.right)

root = Node(50)
for num in [30, 70, 20, 40, 60, 80]:
    insert(root, num)

print("In-order Traversal of BST (Sorted): ", end="")
inorder_traversal(root)
print("\n")


print("=== 5. HASH TABLE (Python Dictionary) ===")
# Hash tables map keys to values using a hash function for O(1) average lookup.
student_grades = {
    "Alice": 92,
    "Bob": 85,
    "Charlie": 98
}
student_grades["Diana"] = 90  # Insert key-value pair
print(f"Hash Table: {student_grades}")
print(f"Lookup Charlie's grade (O(1) time): {student_grades['Charlie']}\n")


print("=== 6. ALGORITHM: BINARY SEARCH ===")
# Efficiently finds a target in a SORTED array by repeatedly halving the search space.
def binary_search(sorted_arr, target):
    low = 0
    high = len(sorted_arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if sorted_arr[mid] == target:
            return mid  # Target found, return index
        elif sorted_arr[mid] < target:
            low = mid + 1  # Discard left half
        else:
            high = mid - 1  # Discard right half
    return -1  # Target not found

sorted_numbers = [10, 23, 35, 47, 59, 72, 88, 95]
target_val = 72
result_index = binary_search(sorted_numbers, target_val)
print(f"Searching for {target_val} in {sorted_numbers}")
print(f"Found at index: {result_index}")

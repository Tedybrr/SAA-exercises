#1 
def count_characters(arr):
    if len(arr) == 0:
        return 0

    return len(arr[0]) + count_characters(arr[1:])


arr = ["ab", "c", "def", "ghij"]

print("Total characters =", count_characters(arr))



#2 
def triangular(n):
    if n == 1:
        return 1

    return n + triangular(n - 1)


n = int(input("Enter N: "))

print("Triangular number =", triangular(n))



#3 
def find_x(s, index=0):
    if s[0] == "x":
        return index

    return find_x(s[1:], index + 1)


s = input("Enter a string: ")

print("Index of x =", find_x(s))



#4
def unique_paths(rows, cols):
    if rows == 1 or cols == 1:
        return 1

    return unique_paths(rows - 1, cols) + unique_paths(rows, cols - 1)


rows = int(input("Enter rows: "))
cols = int(input("Enter columns: "))

print("Number of paths =", unique_paths(rows, cols))

#1 
def greatest_number(arr):
    greatest = arr[0]

    for i in range(1, len(arr)):
        if arr[i] > greatest:
            greatest = arr[i]

    return greatest


arr = [5, 12, 3, 25, 8, 17]

print("Greatest number =", greatest_number(arr))



#2 
def contains_x(s):
    for i in range(len(s)):
        if s[i] == "X":
            return True

    return False


s = input("Enter a string: ")

if contains_x(s):
    print("X is present")
else:
    print("X is not present")



#3 
def reverse_array(arr):
    left = 0
    right = len(arr) - 1

    while left < right:
        temp = arr[left]
        arr[left] = arr[right]
        arr[right] = temp

        left = left + 1
        right = right - 1

    return arr


arr = [1, 2, 3, 4, 5]

print("Original array:", arr)
reverse_array(arr)
print("Reversed array:", arr)



#4 
def staircase(n):
    if n == 0:
        return 1

    if n < 0:
        return 0

    return staircase(n - 1) + staircase(n - 2) + staircase(n - 3)


n = int(input("Enter the number of steps: "))

print("Number of possible paths =", staircase(n))

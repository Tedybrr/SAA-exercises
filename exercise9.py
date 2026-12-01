#1
def maxSubsectionSum(array):
    greatest_sum = array[0]
    current_sum = array[0]

    for i in range(1, len(array)):
        current_sum = max(array[i], current_sum + array[i])

        if current_sum > greatest_sum:
            greatest_sum = current_sum

    return greatest_sum


array = [3, -4, 4, -3, 5, -9]

print("Largest sum:", maxSubsectionSum(array))



#2
def binarySearch(array, target):
    left = 0
    right = len(array) - 1

    while left <= right:

        middle = (left + right) // 2

        if array[middle] == target:
            return middle

        elif target < array[middle]:
            right = middle - 1

        else:
            left = middle + 1

    return -1


array = [1, 3, 5, 7, 9, 11, 13]

target = 7

result = binarySearch(array, target)

print("Index:", result)



#3
def findFrequency(array):
    frequency = {}

    for element in array:

        if element in frequency:
            frequency[element] += 1

        else:
            frequency[element] = 1

    return frequency


array = [1, 2, 3, 2, 4, 1, 2, 5, 3]

result = findFrequency(array)

print(result)



#4
def findMissingNumber(array):

    n = len(array)

    expected_sum = n * (n + 1) // 2

    actual_sum = sum(array)

    return expected_sum - actual_sum


array = [2, 3, 0, 6, 1, 5]

print("Missing number:", findMissingNumber(array))

array2 = [8, 2, 3, 9, 4, 7, 5, 0, 6]

print("Missing number:", findMissingNumber(array2))

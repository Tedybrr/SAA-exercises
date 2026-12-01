#1
def highestProduct(array):

    greatest = float('-inf')
    second_greatest = float('-inf')

    smallest = float('inf')
    second_smallest = float('inf')

    for num in array:

        if num > greatest:
            second_greatest = greatest
            greatest = num

        elif num > second_greatest:
            second_greatest = num

        if num < smallest:
            second_smallest = smallest
            smallest = num

        elif num < second_smallest:
            second_smallest = num

    return max(greatest * second_greatest,
               smallest * second_smallest)


array = [5, -10, -6, 9, 4]

print("Highest product:", highestProduct(array))



#2
def sortTemperatures(array):

    count = [0] * 21

    for temp in array:
        index = int(round(temp * 10)) - 360
        count[index] += 1

    result = []

    for i in range(len(count)):
        for j in range(count[i]):
            result.append((i + 360) / 10)

    return result


temperatures = [37.0, 36.7, 36.2, 37.2, 37.2,
                36.6, 36.9, 36.8, 36.7, 36.2]

print("Sorted temperatures:", sortTemperatures(temperatures))



#3
def longestConsecutive(array):

    numbers = set(array)
    longest = 0

    for num in numbers:

        if num - 1 not in numbers:

            current_num = num
            current_length = 1

            while current_num + 1 in numbers:
                current_num += 1
                current_length += 1

            longest = max(longest, current_length)

    return longest


array = [10, 5, 12, 3, 55, 30, 4, 11, 2]

print("Longest consecutive sequence:", longestConsecutive(array))

array2 = [19, 13, 15, 12, 18, 14, 17, 11]

print("Longest consecutive sequence:", longestConsecutive(array2))

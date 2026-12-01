#Compare the performance of the different sorting methods in terms of speed. 
#Explore different variations of the input data – number of elements, degree of pre-sorting, and so on.

import random
import time
import sys

sys.setrecursionlimit(10000)


def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        sorted_array = True
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                sorted_array = False
        if sorted_array:
            break


def insertion_sort(arr):
    for i in range(1, len(arr)):
        value = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > value:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = value


def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        lowest = i
        for j in range(i + 1, n):
            if arr[j] < arr[lowest]:
                lowest = j
        arr[i], arr[lowest] = arr[lowest], arr[i]


def quicksort(arr, left, right):
    if left < right:
        pivot = arr[right]
        i = left

        for j in range(left, right):
            if arr[j] <= pivot:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1

        arr[i], arr[right] = arr[right], arr[i]

        quicksort(arr, left, i - 1)
        quicksort(arr, i + 1, right)


def shell_sort(arr):
    gap = len(arr) // 2

    while gap > 0:
        for i in range(gap, len(arr)):
            value = arr[i]
            j = i

            while j >= gap and arr[j - gap] > value:
                arr[j] = arr[j - gap]
                j -= gap

            arr[j] = value

        gap //= 2


def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left

    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def heap_sort(arr):
    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)


def merge(arr, left, middle, right):
    L = arr[left:middle + 1]
    R = arr[middle + 1:right + 1]

    i = j = 0
    k = left

    while i < len(L) and j < len(R):
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        k += 1

    while i < len(L):
        arr[k] = L[i]
        i += 1
        k += 1

    while j < len(R):
        arr[k] = R[j]
        j += 1
        k += 1


def merge_sort(arr, left, right):
    if left < right:
        middle = (left + right) // 2
        merge_sort(arr, left, middle)
        merge_sort(arr, middle + 1, right)
        merge(arr, left, middle, right)


algorithms = {
    "Bubble Sort": bubble_sort,
    "Insertion Sort": insertion_sort,
    "Selection Sort": selection_sort,
    "Quick Sort": lambda a: quicksort(a, 0, len(a) - 1),
    "Shell Sort": shell_sort,
    "Heap Sort": heap_sort,
    "Merge Sort": lambda a: merge_sort(a, 0, len(a) - 1)
}


def create_data(n, data_type):
    arr = list(range(n))

    if data_type == "Random":
        random.shuffle(arr)

    elif data_type == "Reverse":
        arr.reverse()

    elif data_type == "Partially sorted":
        random.shuffle(arr)
        # Sort approximately 80% of the array
        arr[:int(n * 0.8)] = sorted(arr[:int(n * 0.8)])

    return arr


def benchmark():
    sizes = [100, 500, 1000, 2000]
    data_types = ["Random", "Sorted", "Reverse", "Partially sorted"]

    for data_type in data_types:
        print("\nData:", data_type)

        for n in sizes:
            original = create_data(n, data_type)
            print(f"\nArray size: {n}")

            for name, algorithm in algorithms.items():
                arr = original.copy()

                start = time.perf_counter()
                algorithm(arr)
                elapsed = time.perf_counter() - start

                assert arr == sorted(original)

                print(f"{name:16} {elapsed:.6f} seconds")


benchmark()

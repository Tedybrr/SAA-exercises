#1 
N = int(input("Enter the number of elements: "))

arr = []

for i in range(N):
    x = int(input("arr[" + str(i) + "] = "))
    arr.append(x)

print("Unique elements:")

for i in range(N):
    count = 0

    for j in range(N):
        if arr[i] == arr[j]:
            count = count + 1

    if count == 1:
        print(arr[i], end=" ")



#2 
N = int(input("Enter the number of elements: "))

arr = []

for i in range(N):
    x = int(input("arr[" + str(i) + "] = "))
    arr.append(x)

for i in range(N):
    count = 0
    already_counted = False

    for j in range(i):
        if arr[i] == arr[j]:
            already_counted = True

    if already_counted == False:
        for j in range(N):
            if arr[i] == arr[j]:
                count = count + 1

        print(arr[i], "-", count, "times")



#3 
N = int(input("Enter the number of elements: "))

arr = []

for i in range(N):
    x = int(input("arr[" + str(i) + "] = "))
    arr.append(x)

maximum = arr[0]
second = None

for i in range(N):
    if arr[i] > maximum:
        second = maximum
        maximum = arr[i]
    elif arr[i] < maximum:
        if second == None or arr[i] > second:
            second = arr[i]

if second == None:
    print("There is no second largest element")
else:
    print("Second largest =", second)




#4 
N = int(input("Enter the size of the matrix: "))

arr = []

print("Enter the matrix elements:")

for i in range(N):
    row = []

    for j in range(N):
        x = int(input("arr[" + str(i) + "][" + str(j) + "] = "))
        row.append(x)

    arr.append(row)

symmetric = True

for i in range(N):
    for j in range(N):
        if arr[i][j] != arr[j][i]:
            symmetric = False

if symmetric:
    print("YES")
else:
    print("NO")




#5 
n = int(input("Enter n (rows of A): "))
m = int(input("Enter m (columns of A / rows of B): "))
k = int(input("Enter k (columns of B): "))

A = []
B = []

print("Enter matrix A:")

for i in range(n):
    row = []

    for j in range(m):
        x = int(input("A[" + str(i) + "][" + str(j) + "] = "))
        row.append(x)

    A.append(row)

print("Enter matrix B:")

for i in range(m):
    row = []

    for j in range(k):
        x = int(input("B[" + str(i) + "][" + str(j) + "] = "))
        row.append(x)

    B.append(row)

C = []

for i in range(n):
    row = []

    for j in range(k):
        s = 0

        for t in range(m):
            s = s + A[i][t] * B[t][j]

        row.append(s)

    C.append(row)

print("Result matrix C:")

for i in range(n):
    for j in range(k):
        print(C[i][j], end=" ")
    print()



#6 
N = int(input("Enter the size of the matrix: "))

arr = []

print("Enter the matrix elements:")

for i in range(N):
    row = []

    for j in range(N):
        x = int(input("arr[" + str(i) + "][" + str(j) + "] = "))
        row.append(x)

    arr.append(row)

rotated = []

for i in range(N):
    row = []

    for j in range(N):
        row.append(arr[N - 1 - j][i])

    rotated.append(row)

print("Rotated matrix:")

for i in range(N):
    for j in range(N):
        print(rotated[i][j], end=" ")
    print()

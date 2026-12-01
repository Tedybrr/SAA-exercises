#1
import math

a = float(input('a = '))
b = float(input('b = '))
c = float(input('c = '))

p = (a + b + c) / 2
s = math.sqrt(p * (p - a) * (p - b) * (p - c))

print('s = ', s)



#2
n = int(input("Enter a three-digit number: "))

a = n // 100
b = (n // 10) % 10
c = n % 10

s = a + b + c

print("Sum =", s)



#3
a = int(input("a = "))
b = int(input("b = "))

c = a * b
b = c // b
a = c // a

print("a =", a)
print("b =", b)



#4
a = int(input("a = "))
b = int(input("b = "))

a = a + b
b = a - b
a = a - b

print("a =", a)
print("b =", b)



#5
import math

A = float(input("A = "))
B = float(input("B = "))
a = float(input("Side a = "))

C = 180 - A - B

b = a * math.sin(math.radians(B)) / math.sin(math.radians(A))
c = a * math.sin(math.radians(C)) / math.sin(math.radians(A))

p = a + b + c

print("C =", C)
print("b =", b)
print("c =", c)
print("Perimeter =", p)



#6
a = int(input("a = "))
b = int(input("b = "))
c = int(input("c = "))

if a > b:
    maximum = a
else:
    maximum = b

if c > maximum:
    maximum = c

print("max =", maximum)



#7
year = int(input("Enter a year: "))

if year % 400 == 0:
    print("YES")
elif year % 4 == 0 and year % 100 != 0:
    print("YES")
else:
    print("NO")



#8
n = int(input("Enter n: "))

fact = 1

for i in range(1, n + 1):
    fact = fact * i

print(n, "! =", fact)



#9 
n = int(input("Enter a natural number: "))

s = 0

while n > 0:
    digit = n % 10
    s = s + digit
    n = n // 10

print("Sum =", s)



#10 
N = 5

n = int(input("Enter n: "))

arr = []

for i in range(N):
    x = int(input("arr[" + str(i) + "] = "))
    arr.append(x)

maximum = arr[0]
s = 0
k = 0
p = 0

for i in range(N):
    s = s + arr[i]

    if arr[i] > maximum:
        maximum = arr[i]

    if arr[i] % 2 != 0:
        k = k + 1

    if arr[i] < 0:
        if n == arr[i]:
            p = 1

print("max =", maximum)
print("k =", k)
print("avg =", s / N)

if p == 1:
    print("YES")
else:
    print("NO")



#11 
N = int(input("Enter the number of elements: "))

arr = []

for i in range(N):
    x = int(input("arr[" + str(i) + "] = "))
    arr.append(x)

k = 0

for i in range(N - 1):
    if (arr[i] < 0 and arr[i + 1] > 0) or (arr[i] > 0 and arr[i + 1] < 0):
        k = k + 1

print("Number of pairs =", k)

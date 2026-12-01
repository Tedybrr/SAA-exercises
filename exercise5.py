#1 
def add_until_100(array, n):
    if n == 0:
        return 0

    previous_sum = add_until_100(array, n - 1)

    if array[n - 1] + previous_sum > 100:
        return previous_sum
    else:
        return array[n - 1] + previous_sum



#2 
def golomb(n, memo=None):
    if memo is None:
        memo = {}

    if n in memo:
        return memo[n]

    if n == 1:
        memo[n] = 1
    else:
        memo[n] = 1 + golomb(n - golomb(n - 1, memo), memo)

    return memo[n]



#3
def unique_paths(rows, columns, memo=None):
    if memo is None:
        memo = {}

    if (rows, columns) in memo:
        return memo[(rows, columns)]

    if rows == 1 or columns == 1:
        return 1

    memo[(rows, columns)] = (
        unique_paths(rows - 1, columns, memo) +
        unique_paths(rows, columns - 1, memo)
    )

    return memo[(rows, columns)]

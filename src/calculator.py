# @doc-me
def fn(a, b, c):
    arr = []
    for i in range(len(a)):
        arr.append(a[i] * b * c)
    return sum(arr)
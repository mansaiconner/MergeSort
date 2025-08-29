def mergeSort(arr):
    if len(arr) > 1:
        left, right = partition(arr)
        mergeSort(left)
        mergeSort(right)
        merge(left, right, arr)
    
    

# partition divides the array in half
def partition(arr):
    n = len(arr) // 2
    left = arr[0:n]
    right = arr[n::]
    return left, right

# merge takes in 3 arrays, the left array, the right array, and the original array
def merge(left, right, arr):
    l = 0
    r = 0
    i = 0

    while l < len(left) and r < len(right):
        if left[l] < right[r]:
            arr[i] = left[l]
            i += 1
            l += 1
        else:
            arr[i] = right[r]
            i += 1 
            r += 1
    while l < len(left):
        arr[i] = left[l]
        i += 1
        l += 1
    while r < len(right):
        arr[i] = right[r]
        i += 1 
        r += 1



arr = [44, 12, 39, 69, 2, 48, 11]
mergeSort(arr)
print(arr)
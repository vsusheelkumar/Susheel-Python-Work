arr = [9,4,10,2,5,8,3,5]
arr.sort()
target = 10
l = 0
r = len(arr) - 1

while l <= r:
    m = l + (r - l) // 2  # <-- move this here

    if arr[m] == target:
        print("The target is found in the array")
        break
    elif arr[m] < target:
        l = m + 1
    else:
        r = m - 1

    print("hi")
else:
    print("not found in the list")
    

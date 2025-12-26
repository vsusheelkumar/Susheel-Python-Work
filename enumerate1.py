nums = [2,7,11,15]
target = 9
d = {}
for i,j in enumerate(nums):
    if target - j in d:
        return []
def power_set(arr):
    n = len(arr)
    result = []
    for mask in range(1 << n):
        subset = [arr[i] for i in range(n) if mask & (1 << i)]
        result.append(subset)
    return result

nums = [1, 2, 3]
print(power_set(nums))

def find_min_max_sequential(arr):

    min_value = arr[0]
    max_value = arr[0]

    comparisons = 0

    for value in arr[1:]:

        comparisons += 1

        if value < min_value:
            min_value = value

    for value in arr[1:]:

        comparisons += 1

        if value > max_value:
            max_value = value

    return min_value, max_value, comparisons

def find_min_max_divide_conquer(arr):

    if len(arr) == 1:
        return arr[0], arr[0], 0

    mid = len(arr) // 2

    left_min, left_max, left_count = find_min_max_divide_conquer(arr[:mid])

    right_min, right_max, right_count = find_min_max_divide_conquer(arr[mid:])

    comparisons = left_count + right_count + 2

    min_value = min(left_min, right_min)
    max_value = max(left_max, right_max)

    return min_value, max_value, comparisons

# Test both methods

sensor_data = [45, 12, 89, 23, 67, 5, 100, 34]

print("Sequential Scan")
print("-" * 30)

min_val, max_val, comparisons = find_min_max_sequential(sensor_data)

print("Minimum:", min_val)
print("Maximum:", max_val)
print("Comparisons:", comparisons)


print("\nDivide and Conquer")
print("-" * 30)

min_val, max_val, comparisons = find_min_max_divide_conquer(sensor_data)

print("Minimum:", min_val)
print("Maximum:", max_val)
print("Comparisons:", comparisons)

print("\nComparison Count Analysis")
print("=" * 45)

test_sizes = [8, 16, 1024]

for n in test_sizes:

    sensor_data = list(range(1, n + 1))

    seq_result = find_min_max_sequential(sensor_data)
    dc_result = find_min_max_divide_conquer(sensor_data)

    print(f"\nn = {n}")
    print(f"Sequential Comparisons: {seq_result[2]}")
    print(f"Divide and Conquer Comparisons: {dc_result[2]}")
    print(f"Theoretical Comparisons: {2 * n - 2}")
    print("-" * 35)
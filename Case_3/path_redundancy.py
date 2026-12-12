import time
def count_sequences(n):

    # Base Cases
    if n == 1:
        return 1

    if n == 2:
        return 2

    # Recursive Case
    return count_sequences(n - 1) + count_sequences(n - 2)


# Test the algorithm
n = 4

result = count_sequences(n)

print("AGV Lane Switch Analysis")
print("-" * 35)
print(f"Number of checkpoints: {n}")
print(f"Total possible sequences: {result}")



# Count the total number of recursive calls

def count_recursive_calls(n):

    # Base Cases
    if n == 1 or n == 2:
        return 1

    # Recursive Case
    return (
        count_recursive_calls(n - 1)
        + count_recursive_calls(n - 2)
        + 1
    )


# Test recursive call counting
print("\nRecursive Call Analysis")
print("-" * 35)

for n in range(1, 7):

    calls = count_recursive_calls(n)

    print(f"n = {n} | Total Calls = {calls}")


# Display the recursion tree

def print_recursion_tree(n, level=0):

    print("    " * level + f"count_sequences({n})")

    if n == 1 or n == 2:
        return

    print_recursion_tree(n - 1, level + 1)
    print_recursion_tree(n - 2, level + 1)


print("\nRecursion Tree for n = 6")
print("-" * 35)

print_recursion_tree(6)


# Verify exponential growth bounds

print("\nExponential Growth Verification")
print("-" * 55)

for n in range(2, 11):

    calls = count_recursive_calls(n)

    lower_bound = 2 ** (n / 2)
    upper_bound = 2 ** n

    print(f"n = {n}")
    print(f"Recursive Calls: {calls}")
    print(f"Lower Bound: {lower_bound:.2f}")
    print(f"Upper Bound: {upper_bound}")
    print("-" * 30)

def count_sequences_iterative(n):

    if n == 1:
        return 1

    if n == 2:
        return 2

    prev2 = 1
    prev1 = 2

    for i in range(3, n + 1):

        current = prev1 + prev2

        prev2 = prev1
        prev1 = current

    return prev1


print("\nNaive Recursion vs Iterative DP")
print("-" * 45)

for n in range(1, 11):

    recursive_result = count_sequences(n)
    iterative_result = count_sequences_iterative(n)

    print(f"n = {n}")
    print(f"Naive Result: {recursive_result}")
    print(f"Iterative Result: {iterative_result}")
    print(f"Match: {recursive_result == iterative_result}")
    print("-" * 30)

    print("\nPerformance Benchmark")
print("=" * 50)

test_values = [10, 20, 30, 40]

for n in test_values:

    start = time.perf_counter()
    count_sequences(n)
    recursive_time = time.perf_counter() - start

    start = time.perf_counter()
    count_sequences_iterative(n)
    iterative_time = time.perf_counter() - start

    print(f"\nn = {n}")
    print(f"Naive Recursion Time: {recursive_time:.6f} seconds")
    print(f"Iterative DP Time: {iterative_time:.6f} seconds")
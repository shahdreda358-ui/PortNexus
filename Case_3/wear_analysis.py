
def container_moves(n, i):
    """
    Calculate how many times container i moves.
    Container 1 is the lightest.
    Container n is the heaviest.
    """

    return 2 ** (n - i)


# Test the function
n = 5

print("Container Movement Analysis")
print("-" * 35)

for i in range(1, n + 1):

    moves = container_moves(n, i)

    print(f"Container {i}: {moves} moves")


# Verify the total number of container movements

n = 5

total_moves = 0

for i in range(1, n + 1):

    moves = container_moves(n, i)

    total_moves += moves

formula_moves = 2**n - 1

print("\nMovement Verification")
print("-" * 35)

print("Sum of container movements:", total_moves)
print("Tower of Hanoi formula:", formula_moves)

if total_moves == formula_moves:
    print("Verification: Successful!")
else:
    print("Verification: Failed!")


# Calculate the total mechanical stress cost

def calculate_stress_cost(n):

    total_cost = 0

    for i in range(1, n + 1):

        moves = container_moves(n, i)

        stress_per_move = i

        total_cost += moves * stress_per_move

    return total_cost


# Test with 5 containers
n = 5

calculated_cost = calculate_stress_cost(n)

formula_cost = 2**(n + 1) - n - 2

print("\nMechanical Stress Analysis")
print("-" * 35)

print("Calculated Stress Cost:", calculated_cost)
print("Formula Stress Cost:", formula_cost)

if calculated_cost == formula_cost:
    print("Cost Verification: Successful!")
else:
    print("Cost Verification: Failed!")


# Verify stress cost for n = 1 to 10

print("\nStress Cost Verification Table")
print("-" * 65)
print(f"{'Containers':<15}{'Calculated':<15}{'Formula':<15}{'Status'}")
print("-" * 65)

for n in range(1, 11):

    calculated = calculate_stress_cost(n)

    formula = 2**(n + 1) - n - 2

    status = "Passed" if calculated == formula else "Failed"

    print(f"{n:<15}{calculated:<15}{formula:<15}{status}")


# Identify the container with the highest cumulative wear

n = 5

print("\nContainer Wear Analysis")
print("-" * 40)

for i in range(1, n + 1):

    moves = container_moves(n, i)

    cumulative_wear = moves * i

    print(f"Container {i}: {cumulative_wear} stress credits")


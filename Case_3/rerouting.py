

# 1. Tower of Hanoi Algorithm

def tower_of_hanoi(n, source, auxiliary, destination):

    # Base Case
    if n == 1:
        print(f"Move container 1 from {source} to {destination}")
        return 1

    # Step 1: Move n-1 containers to auxiliary
    moves = tower_of_hanoi(n - 1, source, destination, auxiliary)

    # Step 2: Move the largest container
    print(f"Move container {n} from {source} to {destination}")
    moves += 1

    # Step 3: Move n-1 containers to destination
    moves += tower_of_hanoi(n - 1, auxiliary, source, destination)

    return moves


# 2. Calculate Crane Transfer Time

def calculate_transfer_time(n):

    total_moves = 2**n - 1

    movement_time = 45  # seconds per movement

    total_time = total_moves * movement_time

    return total_moves, total_time


# 3. Verify the Recurrence Relation

def recurrence_moves(n):

    if n == 1:
        return 1

    return 2 * recurrence_moves(n - 1) + 1


# 4. Main Testing Section

if __name__ == "__main__":

    # Test Tower of Hanoi
    n = 3

    total_moves = tower_of_hanoi(n, "A", "B", "C")

    print("\nTotal crane movements:", total_moves)
    print("Expected movements:", 2**n - 1)

    # Transfer Time Analysis
    container_counts = [5, 10, 20]

    print("\nCrane Transfer Time Analysis")
    print("-" * 50)

    for n in container_counts:

        moves, time_seconds = calculate_transfer_time(n)

        hours = time_seconds // 3600
        minutes = (time_seconds % 3600) // 60
        seconds = time_seconds % 60

        print(f"\nContainers: {n}")
        print(f"Total Moves: {moves}")
        print(f"Total Time: {time_seconds} seconds")

        print(
            f"Formatted Time: {hours} hours, "
            f"{minutes} minutes, {seconds} seconds"
        )

    # Recurrence Verification
    print("\nRecurrence Verification")
    print("-" * 40)

    for n in range(1, 11):

        recursive_result = recurrence_moves(n)
        formula_result = 2**n - 1

        print(
            f"n = {n} | "
            f"Recurrence = {recursive_result} | "
            f"Formula = {formula_result}"
        )

    # Complexity Analysis
    print("\nComplexity Analysis")
    print("Recurrence: M(n) = 2M(n-1) + 1")
    print("Base Case: M(1) = 1")
    print("Master Theorem: Not directly applicable")
    print("Time Complexity: O(2^n)")

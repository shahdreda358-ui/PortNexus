
import os
import sys
import time
import streamlit as st

# Add Case 3 folder to Python path
CASE3_DIR = os.path.dirname(os.path.abspath(__file__))

if CASE3_DIR not in sys.path:
    sys.path.insert(0, CASE3_DIR)

from rerouting import calculate_transfer_time, recurrence_moves
from wear_analysis import container_moves, calculate_stress_cost
from path_redundancy import (
    count_sequences,
    count_sequences_iterative,
    count_recursive_calls,
)
from voltage_extremes import (
    find_min_max_sequential,
    find_min_max_divide_conquer,
)


def show_page():

    st.title("🚢 PortNexus Automated Container Terminal")
    st.subheader("Case 3: Gantry Crane & Yard Combinatorics")

    st.write(
        """
        This dashboard demonstrates the application of
        Recursion and Divide and Conquer algorithms
        in automated container terminal operations.
        """
    )

    st.divider()

    st.header("Algorithm Tasks")

    task = st.selectbox(
        "Select a Task",
        [
            "Task 3.1 - Container Stack Re-marshaling",
            "Task 3.2 - Crane Cable Stress & Wear",
            "Task 3.3 - AGV Lane Switch Sequences",
            "Task 3.4 - Axle-Load Sensor Extremes",
        ],
        key="case3_task",
    )

    st.write(f"Selected: **{task}**")

    # ==========================================
    # Task 3.1
    # ==========================================

    if task == "Task 3.1 - Container Stack Re-marshaling":

        st.header("Task 3.1: Container Stack Re-marshaling")

        st.write(
            "Explore the Tower of Hanoi algorithm and calculate crane movements."
        )

        n = st.number_input(
            "Enter number of containers:",
            min_value=1,
            max_value=20,
            value=5,
            step=1,
            key="hanoi_n",
        )

        moves, time_seconds = calculate_transfer_time(n)

        col1, col2 = st.columns(2)

        col1.metric("Total Crane Movements", f"{moves:,}")
        col2.metric("Total Transfer Time", f"{time_seconds:,} seconds")

        st.subheader("Recurrence Verification")

        recurrence_result = recurrence_moves(n)
        formula_result = 2**n - 1

        col1, col2 = st.columns(2)

        col1.metric("Recurrence Result", f"{recurrence_result:,}")
        col2.metric("Formula Result", f"{formula_result:,}")

        if recurrence_result == formula_result:
            st.success("The recurrence and mathematical formula match!")

    # ==========================================
    # Task 3.2
    # ==========================================

    elif task == "Task 3.2 - Crane Cable Stress & Wear":

        st.header("Task 3.2: Crane Cable Stress & Wear Analysis")

        st.write(
            "Analyze the movement frequency and cumulative wear of each container."
        )

        n = st.number_input(
            "Enter number of containers:",
            min_value=1,
            max_value=20,
            value=5,
            step=1,
            key="wear_n",
        )

        st.subheader("Container Movement Analysis")

        wear_data = []

        for i in range(1, n + 1):

            movements = container_moves(n, i)
            cumulative_wear = i * movements

            wear_data.append(
                {
                    "Container": f"Container {i}",
                    "Movements": movements,
                    "Cumulative Wear": cumulative_wear,
                }
            )

        st.dataframe(wear_data, use_container_width=True)

        st.subheader("Total Stress Cost")

        total_cost = calculate_stress_cost(n)
        formula_cost = 2 ** (n + 1) - n - 2

        col1, col2 = st.columns(2)

        col1.metric("Calculated Stress Cost", f"{total_cost:,}")
        col2.metric("Formula Stress Cost", f"{formula_cost:,}")

        if total_cost == formula_cost:
            st.success(
                "The calculated stress cost matches the mathematical formula!"
            )

    # ==========================================
    # Task 3.3
    # ==========================================

    elif task == "Task 3.3 - AGV Lane Switch Sequences":

        st.header("Task 3.3: AGV Lane Switch Sequences")

        st.write(
            "Compare Naive Recursion with Iterative Dynamic Programming "
            "for counting AGV lane switch sequences."
        )

        n = st.number_input(
            "Enter the number of lane sections:",
            min_value=1,
            max_value=40,
            value=10,
            step=1,
            key="agv_n",
        )

        st.subheader("Sequence Counting")

        naive_result = count_sequences(n)
        iterative_result = count_sequences_iterative(n)

        col1, col2 = st.columns(2)

        col1.metric("Naive Recursive Result", f"{naive_result:,}")
        col2.metric("Iterative DP Result", f"{iterative_result:,}")

        st.subheader("Recursive Call Analysis")

        recursive_calls = count_recursive_calls(n)

        st.metric("Total Recursive Calls", f"{recursive_calls:,}")

        if naive_result == iterative_result:
            st.success("Both algorithms produce the same result!")

        st.subheader("Complexity Analysis")

        st.write("**Naive Recursion:** O(2ⁿ) - Exponential Time")
        st.write("**Iterative Dynamic Programming:** O(n) - Linear Time")
        st.write("**Iterative Auxiliary Space:** O(1)")

        st.divider()

        st.subheader("Performance Benchmark")

        if st.button("Run Performance Benchmark", key="case3_benchmark"):

            benchmark_data = []

            for size in [10, 20, 30, 40]:

                start_time = time.perf_counter()
                naive_value = count_sequences(size)
                naive_time = time.perf_counter() - start_time

                start_time = time.perf_counter()
                iterative_value = count_sequences_iterative(size)
                iterative_time = time.perf_counter() - start_time

                benchmark_data.append(
                    {
                        "Input Size": size,
                        "Naive Recursion (seconds)": naive_time,
                        "Iterative DP (seconds)": iterative_time,
                        "Results Match": naive_value == iterative_value,
                    }
                )

            st.dataframe(benchmark_data, use_container_width=True)

    # ==========================================
    # Task 3.4
    # ==========================================

    elif task == "Task 3.4 - Axle-Load Sensor Extremes":

        st.header("Task 3.4: Axle-Load Sensor Extremes")

        st.write(
            "Compare Sequential Scan and Divide and Conquer "
            "for finding minimum and maximum axle-load sensor readings."
        )

        n = st.selectbox(
            "Select the number of sensor readings:",
            [8, 16, 1024],
            key="sensor_n",
        )

        sensor_data = [
            (i * 37) % 1000 + 1
            for i in range(n)
        ]

        st.subheader("Sensor Data Analysis")
        st.write(f"Number of readings: **{n}**")

        seq_min, seq_max, seq_comparisons = find_min_max_sequential(
            sensor_data
        )

        dc_min, dc_max, dc_comparisons = find_min_max_divide_conquer(
            sensor_data
        )

        st.subheader("Sequential Scan Results")

        col1, col2, col3 = st.columns(3)

        col1.metric("Minimum Value", seq_min)
        col2.metric("Maximum Value", seq_max)
        col3.metric("Comparisons", seq_comparisons)

        st.subheader("Divide and Conquer Results")

        col1, col2, col3 = st.columns(3)

        col1.metric("Minimum Value", dc_min)
        col2.metric("Maximum Value", dc_max)
        col3.metric("Comparisons", dc_comparisons)

        if seq_min == dc_min and seq_max == dc_max:
            st.success(
                "Both algorithms produce the same minimum and maximum!"
            )

        st.divider()

        st.subheader("Comparison Analysis")

        comparison_data = []

        for size in [8, 16, 1024]:

            data = [
                (i * 37) % 1000 + 1
                for i in range(size)
            ]

            _, _, sequential_count = find_min_max_sequential(data)
            _, _, divide_count = find_min_max_divide_conquer(data)

            comparison_data.append(
                {
                    "Input Size": size,
                    "Sequential Comparisons": sequential_count,
                    "Divide & Conquer Comparisons": divide_count,
                }
            )

        st.dataframe(comparison_data, use_container_width=True)

        st.subheader("Complexity Analysis")

        st.write("**Sequential Scan:** O(n) Time and O(1) Auxiliary Space")
        st.write("**Divide and Conquer:** O(n) Time and O(log n) Recursion Stack")

        st.info(
            "Both algorithms have the same asymptotic time complexity. "
            "Their exact comparison counts depend on the implementations."
        )


if __name__ == "__main__":
    show_page()


import timeit

from original_code import remove_duplicates_slow
from optimized_code import remove_duplicates_fast


# Generate sample student records
def generate_records(size):
    records = []

    for i in range(size):
        records.append({
            "student_id": i % 2000,
            "name": f"Student_{i}"
        })

    return records


# Create 3000 student records
students = generate_records(3000)

# Check that both functions produce the same result
original_result = remove_duplicates_slow(students)
optimized_result = remove_duplicates_fast(students)

if original_result != optimized_result:
    print("ERROR: Both implementations produce different results!")
    exit()

print("Both implementations produce identical results.")
print("Number of input records:", len(students))
print("Number of unique records:", len(optimized_result))


# Measure execution time
original_times = timeit.repeat(
    lambda: remove_duplicates_slow(students),
    number=1,
    repeat=5
)

optimized_times = timeit.repeat(
    lambda: remove_duplicates_fast(students),
    number=1,
    repeat=5
)


# Calculate average execution time
original_average = sum(original_times) / len(original_times)
optimized_average = sum(optimized_times) / len(optimized_times)

print("\nPerformance Results")
print("------------------------------")
print("Original average time:", original_average, "seconds")
print("Optimized average time:", optimized_average, "seconds")

# Calculate speed improvement
if optimized_average > 0:
    speedup = original_average / optimized_average
    print("Speed improvement:", round(speedup, 2), "times faster")

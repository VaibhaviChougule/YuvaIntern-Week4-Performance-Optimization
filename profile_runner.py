
import cProfile
import pstats
import io

from original_code import remove_duplicates_slow
from optimized_code import remove_duplicates_fast


def generate_records(size):
    records = []

    for i in range(size):
        records.append({
            "student_id": i % 2000,
            "name": f"Student_{i}"
        })

    return records


students = generate_records(3000)


def profile_function(function, function_name, output_file):
    profiler = cProfile.Profile()

    profiler.enable()
    function(students)
    profiler.disable()

    # Format profiling results
    stream = io.StringIO()

    stats = pstats.Stats(profiler, stream=stream)
    stats.strip_dirs()
    stats.sort_stats("cumulative")
    stats.print_stats()

    # Save profiling results
    with open(output_file, "w") as file:
        file.write(stream.getvalue())

    print(function_name, "profiling completed.")
    print("Results saved to:", output_file)


# Profile original implementation
profile_function(
    remove_duplicates_slow,
    "Original implementation",
    "profiling_results/original_profile.txt"
)

# Profile optimized implementation
profile_function(
    remove_duplicates_fast,
    "Optimized implementation",
    "profiling_results/optimized_profile.txt"
)


# Week 4 – Performance Optimization Report

## 1. Project Title
Student Record Duplicate Remover – Performance Optimization in Python

## 2. Objective
The objective of this project is to identify and optimize a performance bottleneck in a Python application.

The application removes duplicate student records based on student IDs while preserving the first occurrence of each student.

Two implementations were developed:
- Original implementation using nested loops.
- Optimized implementation using a Python set.

The goal was to improve execution speed without changing the output or functionality.

## 3. Problem Description
When student records contain duplicate IDs, the application must keep only the first occurrence of each student.

The original implementation checks every new record against the records already stored in the result list.

As the number of records increases, these repeated comparisons require more processing time.

## 4. Original Implementation
File: original_code.py

The original implementation uses:
- A list to store unique records.
- A nested loop to compare student IDs.
- A duplicate flag to determine whether a record should be added.

Time complexity: O(n²) in the worst case.

The repeated scanning of existing records is the main performance bottleneck.

## 5. Optimized Implementation
File: optimized_code.py

The optimized implementation uses:
- A list to store unique student records.
- A set to store student IDs that have already appeared.
- Set membership checking to identify duplicates.

Average time complexity: O(n).

The set provides average O(1) membership checking, avoiding repeated scans through the result list.

Additional space complexity: O(n).

The optimized implementation preserves the first occurrence and original record order.

## 6. Benchmarking Methodology

Benchmark file: benchmark.py

Python's timeit module was used to measure execution time.

Test configuration:
- Input records: 3,000
- Unique student IDs: 2,000
- Duplicate records: 1,000
- Number of benchmark repetitions: 5
- Each repetition executed the function once.

The same generated input records were used for both implementations.

The benchmark also verified that both implementations produced identical results before measuring performance.

## 7. Benchmark Results

| Measurement | Original | Optimized |
|---|---:|---:|
| Input records | 3,000 | 3,000 |
| Unique records | 2,000 | 2,000 |
| Average execution time | 0.09540042 sec | 0.00026652 sec |

Measured speed improvement: 357.95 times faster.

The optimized implementation completed the duplicate-removal operation much faster in this benchmark.

## 8. Profiling Analysis

Python's built-in cProfile module was used to examine execution performance.

### Original implementation
File: profiling_results/original_profile.txt

- Total function calls: 2,002
- Total profiled time: 0.113 seconds
- Main function: remove_duplicates_slow
- The nested loop repeatedly compares student IDs.

### Optimized implementation
File: profiling_results/optimized_profile.txt

- Total function calls: 4,002
- Total profiled time: 0.001 seconds
- Main function: remove_duplicates_fast
- Set add operations: 2,000
- List append operations: 2,000

### Profiling observation

The original implementation spends most of its measured time inside the duplicate-removal function because of repeated comparisons.

The optimized implementation uses set membership checking, which avoids repeatedly scanning previously stored records.

The profiling times are rounded and include profiling overhead. Therefore, the timeit benchmark is used for the measured speedup calculation.

## 9. Automated Testing

Testing framework: Python unittest

Test file: tests/test_performance.py

Total test cases: 7

All 7 test cases passed successfully.

Test cases included:
1. Original implementation removes duplicates.
2. Optimized implementation removes duplicates.
3. Both implementations produce identical results.
4. Empty input records.
5. Single student record.
6. Records without duplicates.
7. Preservation of the first occurrence.

Test execution output:

Ran 7 tests in 0.001s

OK

No test failures were reported.

Example of an automated test:
```python
def test_both_implementations_match(self):
    records = [
        {"student_id": 101, "name": "Rahul"},
        {"student_id": 102, "name": "Priya"},
        {"student_id": 101, "name": "Rahul"}
    ]

    original_result = remove_duplicates_slow(records)
    optimized_result = remove_duplicates_fast(records)

    self.assertEqual(original_result, optimized_result)
 ```


## 10. Correctness Verification

Both implementations were executed using the same sample student records.

Original input contained 5 records.

Both implementations returned 3 unique student records:
- Student ID 101 – Rahul
- Student ID 102 – Priya
- Student ID 103 – Amit

The first occurrence of each student ID was preserved.

This confirms that the optimization improved performance without changing the expected output.

## 11. Challenges Faced

1. Understanding why nested loops cause performance problems.
2. Learning how Python sets can improve membership checking.
3. Measuring execution time using timeit.
4. Understanding profiling information generated by cProfile.
5. Verifying that the optimized implementation produces the same results as the original implementation.

## 12. Learning Outcomes

Through this project, I learned:

- How to identify performance bottlenecks in Python programs.
- How nested loops affect execution time.
- How sets provide efficient membership checking.
- How to use timeit for performance benchmarking.
- How to use cProfile and pstats for profiling.
- How to write automated tests using unittest.
- How to compare original and optimized implementations.
- Why correctness must be verified before accepting an optimization.

## 13. Conclusion

This project successfully demonstrated how a Python application can be optimized using appropriate data structures.

The original nested-loop implementation was replaced with a set-based implementation.

Both implementations produced identical results, and all 7 automated tests passed.

In the benchmark using 3,000 records, the optimized implementation achieved a measured speed improvement of approximately 357.95 times.

This project improved my understanding of Python performance analysis, algorithmic efficiency, profiling, benchmarking, and automated testing.

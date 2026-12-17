# Student Record Duplicate Remover – Performance Optimization

## About the Project

This project demonstrates performance optimization in Python by comparing two approaches to removing duplicate student records.

The application identifies duplicate student IDs and keeps only the first occurrence of each student record.

## Project Objectives

- Identify performance bottlenecks.
- Implement an original solution using nested loops.
- Optimize the solution using Python sets.
- Measure execution time using `timeit`.
- Analyze performance using `cProfile`.
- Verify correctness using automated tests.

## Technologies Used

- Python 3
- timeit
- cProfile
- pstats
- unittest

All tools used in this project are part of Python's standard library.

## Project Structure

```text
Week4_Performance_Optimization/
│
├── original_code.py
├── optimized_code.py
├── benchmark.py
├── profile_runner.py
├── performance_report.md
├── README.md
│
├── tests/
│   └── test_performance.py
│
└── profiling_results/
    ├── original_profile.txt
    └── optimized_profile.txt
```

## Performance Results

Benchmark configuration:
- Input records: 3,000
- Unique records: 2,000
- Repetitions: 5

| Implementation | Average Execution Time |
|---|---:|
| Original | 0.09540042 seconds |
| Optimized | 0.00026652 seconds |

Measured speed improvement: **357.95 times faster**.

## Testing Results

Automated tests were executed using Python's unittest framework.

- Total test cases: 7
- Passed: 7
- Failed: 0

All tests passed successfully.

## How to Run the Project

### 1. Run the original implementation

```bash
python original_code.py
```

### 2. Run the optimized implementation

```bash
python optimized_code.py
```

### 3. Run the benchmark

```bash
python benchmark.py
```

### 4. Run automated tests

```bash
python -m unittest discover -s tests -v
```

### 5. Generate profiling reports

```bash
python profile_runner.py
```

The profiling results are saved inside the `profiling_results` folder.

## Key Learning Outcomes

- Understanding performance bottlenecks.
- Comparing nested loops and sets.
- Learning time complexity.
- Using timeit for benchmarking.
- Using cProfile for performance profiling.
- Writing automated tests with unittest.
- Preserving program correctness during optimization.

## Conclusion

The project demonstrates how choosing an appropriate data structure can significantly improve Python application performance while preserving functionality and correctness.
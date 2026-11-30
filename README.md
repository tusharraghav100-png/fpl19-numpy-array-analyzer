# FPL19: NumPy Array Analyzer

A Python program using NumPy to analyze a list of `n` integers (`2 <= n <= 100`).

## Features
- Reads `n` and `n` space-separated integers into a NumPy array.
- Displays the **maximum**, **minimum**, and **mean** (formatted to 2 decimal places).
- Displays elements at odd indices (`1, 3, 5, ...`) using array slicing (`arr[1::2]`).
- Adds `5` to every element using a vectorized operation (`arr + 5`) and displays the resulting array.

## Usage

```bash
pip install -r requirements.txt
python array_analyzer.py
```

## Sample Input / Output Pairs

### Sample 1 (All positive integers)
**Input:**
```text
5
10 20 30 40 50
```

**Output:**
```text
Maximum: 50
Minimum: 10
Mean: 30.00
Elements at indices 1, 3, 5, ...: [20 40]
Array after adding 5: [15 25 35 45 55]
```

### Sample 2 (Mixed negative, zero, and positive integers)
**Input:**
```text
6
-12 0 7 -3 15 4
```

**Output:**
```text
Maximum: 15
Minimum: -12
Mean: 1.83
Elements at indices 1, 3, 5, ...: [ 0 -3  4]
Array after adding 5: [-7  5 12  2 20  9]
```

### Sample 3 (Minimum length `n = 2` with all negative integers)
**Input:**
```text
2
-5 -2
```

**Output:**
```text
Maximum: -2
Minimum: -5
Mean: -3.50
Elements at indices 1, 3, 5, ...: [-2]
Array after adding 5: [0 3]
```

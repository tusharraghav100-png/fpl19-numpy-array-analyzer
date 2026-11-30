import numpy as np


def analyze_array(values: list[int]) -> tuple[int, int, float, np.ndarray, np.ndarray]:
    """Create a NumPy array from values and compute required statistics and transforms."""
    arr = np.array(values, dtype=int)
    maximum = int(np.max(arr))
    minimum = int(np.min(arr))
    mean = float(np.mean(arr))
    odd_index_elements = arr[1::2]
    added_five = arr + 5
    return maximum, minimum, mean, odd_index_elements, added_five


def main() -> None:
    """Read n and n space-separated integers, then display NumPy array analysis."""
    n = int(input().strip())
    if not (2 <= n <= 100):
        raise ValueError("n must satisfy 2 <= n <= 100.")

    values = list(map(int, input().strip().split()))
    if len(values) != n:
        raise ValueError(f"Expected {n} integers, got {len(values)}.")

    maximum, minimum, mean, odd_index_elements, added_five = analyze_array(values)

    print(f"Maximum: {maximum}")
    print(f"Minimum: {minimum}")
    print(f"Mean: {mean:.2f}")
    print(f"Elements at indices 1, 3, 5, ...: {odd_index_elements}")
    print(f"Array after adding 5: {added_five}")


if __name__ == "__main__":
    main()

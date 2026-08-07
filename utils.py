import time
import json
import os


def measure_time(func, *args, **kwargs):
    """
    Measure execution time of a function.
    Returns:
        result, elapsed_time
    """
    start = time.perf_counter()
    result = func(*args, **kwargs)
    end = time.perf_counter()
    return result, end - start


def save_results(filename, data):
    """
    Save benchmark results as JSON.
    """
    os.makedirs("results", exist_ok=True)

    with open(os.path.join("results", filename), "w") as f:
        json.dump(data, f, indent=4)

    print(f"Results saved to results/{filename}")
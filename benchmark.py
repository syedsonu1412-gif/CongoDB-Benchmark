from utils import measure_time, save_results


class Benchmark:

    def __init__(self):
        self.results = {}

    def run_test(self, test_name, function, *args, **kwargs):
        """
        Run a benchmark test and record execution time.
        """
        result, elapsed = measure_time(function, *args, **kwargs)

        self.results[test_name] = {
            "execution_time_seconds": round(elapsed, 6)
        }

        print(f"{test_name} : {elapsed:.6f} seconds")

        return result

    def save(self):
        save_results("benchmark_results.json", self.results)
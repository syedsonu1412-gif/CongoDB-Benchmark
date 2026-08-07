from benchmark import Benchmark


def sample_test():
    """
    Sample benchmark function.
    Replace this later with database queries.
    """
    total = 0
    for i in range(1000000):
        total += i
    return total


def main():
    print("===================================")
    print(" Graph Database Benchmark Suite ")
    print("===================================")

    benchmark = Benchmark()

    benchmark.run_test(
        "Sample Test",
        sample_test
    )

    benchmark.save()

    print("Benchmark completed successfully!")


if __name__ == "__main__":
    main()
import csv
import platform
import random
import tracemalloc
from statistics import median
from time import perf_counter_ns

SEED = 42
SIZES = (100, 1000, 10000)
REPEATS = 5


def insertion_sort(values):
    for index in range(1, len(values)):
        key = values[index]
        position = index - 1
        while position >= 0 and values[position] > key:
            values[position + 1] = values[position]
            position -= 1
        values[position + 1] = key


def merge_sort(values):
    buffer = [0] * len(values)

    def sort_range(start, end):
        if end - start <= 1:
            return

        middle = (start + end) // 2
        sort_range(start, middle)
        sort_range(middle, end)

        left = start
        right = middle
        for index in range(start, end):
            if left < middle and (right == end or values[left] <= values[right]):
                buffer[index] = values[left]
                left += 1
            else:
                buffer[index] = values[right]
                right += 1

        for index in range(start, end):
            values[index] = buffer[index]

    sort_range(0, len(values))


def radix_sort(values):
    maximum = max(values, default=0)
    buffer = [0] * len(values)
    place = 1

    while maximum // place > 0:
        counts = [0] * 10
        for value in values:
            counts[(value // place) % 10] += 1

        for digit in range(1, 10):
            counts[digit] += counts[digit - 1]

        for value in reversed(values):
            digit = (value // place) % 10
            counts[digit] -= 1
            buffer[counts[digit]] = value

        values[:] = buffer
        place *= 10


def measure(sort, original, expected):
    times_ms = []
    peaks_kib = []

    for _ in range(REPEATS):
        values = original.copy()
        start = perf_counter_ns()
        sort(values)
        elapsed = perf_counter_ns() - start
        if values != expected:
            raise ValueError(f"Incorrect result from {sort.__name__}")
        times_ms.append(elapsed / 1_000_000)

    for _ in range(REPEATS):
        values = original.copy()
        tracemalloc.start()
        try:
            sort(values)
            _, peak = tracemalloc.get_traced_memory()
        finally:
            tracemalloc.stop()
        if values != expected:
            raise ValueError(f"Incorrect result from {sort.__name__}")
        peaks_kib.append(peak / 1024)

    return median(times_ms), median(peaks_kib)


def main():
    rng = random.Random(SEED)
    algorithms = (insertion_sort, merge_sort, radix_sort)

    print(f"OS: {platform.platform()}")
    print(f"Python: {platform.python_version()}")
    print(f"Random seed: {SEED}")

    with open("results.csv", "w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output)
        writer.writerow(["size", "input_order", "algorithm", "time_ms", "peak_kib"])

        for size in SIZES:
            original = [rng.randrange(100_000) for _ in range(size)]
            ascending = sorted(original)
            inputs = (
                ("random", original),
                ("ascending", ascending),
                ("descending", ascending[::-1]),
            )
            for order, values in inputs:
                for sort in algorithms:
                    print(f"Running {size} / {order} / {sort.__name__}", flush=True)
                    time_ms, peak_kib = measure(sort, values, ascending)
                    writer.writerow([
                        size, order, sort.__name__, f"{time_ms:.6f}", f"{peak_kib:.3f}"
                    ])

    print("Done: 27 combinations verified. Results saved to results.csv.")


if __name__ == "__main__":
    main()
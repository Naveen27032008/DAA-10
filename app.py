from flask import Flask, render_template, request
import random
import time
import sys

sys.setrecursionlimit(20000)

app = Flask(__name__)


def partition(arr, low, high, counter):
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        counter[0] += 1

        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


def deterministic_quicksort(arr, low, high, counter):
    if low < high:
        pi = partition(arr, low, high, counter)

        deterministic_quicksort(
            arr, low, pi - 1, counter
        )

        deterministic_quicksort(
            arr, pi + 1, high, counter
        )


def randomized_quicksort(arr, low, high, counter):
    if low < high:

        # Select random pivot
        rand_idx = random.randint(low, high)

        arr[rand_idx], arr[high] = (
            arr[high],
            arr[rand_idx]
        )

        pi = partition(arr, low, high, counter)

        randomized_quicksort(
            arr, low, pi - 1, counter
        )

        randomized_quicksort(
            arr, pi + 1, high, counter
        )


def run_test(sort_function, arr):
    data = arr[:]
    counter = [0]

    start = time.perf_counter()

    sort_function(
        data,
        0,
        len(data) - 1,
        counter
    )

    elapsed = (time.perf_counter() - start) * 1000

    return counter[0], elapsed, data


@app.route("/", methods=["GET", "POST"])
def index():

    results = None
    error = None
    input_data = ""

    if request.method == "POST":

        input_data = request.form.get("numbers", "").strip()

        try:
            if not input_data:
                raise ValueError("Please enter some numbers.")

            # Accept comma or space separated input
            input_data = input_data.replace(",", " ")

            arr = list(map(int, input_data.split()))

            if len(arr) < 2:
                raise ValueError(
                    "Please enter at least 2 numbers."
                )

            # Deterministic Quick Sort
            d_comps, d_time, d_sorted = run_test(
                deterministic_quicksort,
                arr
            )

            # Randomized Quick Sort
            r_comps, r_time, r_sorted = run_test(
                randomized_quicksort,
                arr
            )

            results = {
                "input": arr,
                "size": len(arr),

                "d_comps": d_comps,
                "d_time": d_time,
                "d_sorted": d_sorted,

                "r_comps": r_comps,
                "r_time": r_time,
                "r_sorted": r_sorted
            }

        except ValueError as e:
            error = str(e)

    return render_template(
        "index.html",
        results=results,
        error=error,
        input_data=input_data
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )


import time


def calculate_sum():
    total = 0

    for i in range(1000000):
        total += i

    return total


def calculate_product():
    result = 1

    for i in range(1, 1000):
        result = (result + i) % 1000000007

    return result


def process_data():
    data = []

    for i in range(50000):
        data.append(i * 2)

    return len(data)


def slow_function():
    time.sleep(0.2)
    return "Slow function completed"


def main():

    print("Starting Python Program...")

    sum_result = calculate_sum()

    calculate_product()
    calculate_product()
    calculate_product()

    data_count = process_data()

    slow_function()
    slow_function()

    print("Sum:", sum_result)
    print("Processed items:", data_count)

    print("Program Completed!")


if __name__ == "__main__":
    main()

import sys


def mean(numbers):
    return sum(numbers) / len(numbers)


def median(numbers):
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    return sorted_nums[mid]


if __name__ == "__main__":
    nums = [float(x) for x in sys.argv[1:]]
    if not nums:
        print("Usage: python stats.py <number1> <number2> ...")
        sys.exit(1)

    print(f"Count:  {len(nums)}")
    print(f"Mean:   {mean(nums)}")
    print(f"Median: {median(nums)}")
    print(f"Min:    {min(nums)}")
    print(f"Max:    {max(nums)}")

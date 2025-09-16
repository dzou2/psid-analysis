# src/data_summary.py
"""
A simple script to demonstrate basic data operations
"""

def main():
    # Sample earnings data (in thousands)
    earnings_data = [45, 52, 38, 67, 43, 55, 49, 61, 39, 58]

    # Mean: sum all values, divide by count
    total = 0
    count = 0
    for value in earnings_data:
        total += value
        count += 1
    mean_earnings = total / count

    # Median: sort list, take middle (or average of two middle values if even)
    sorted_data = sorted(earnings_data)
    n = len(sorted_data)
    if n % 2 == 1:  # odd
        median_earnings = sorted_data[n // 2]
    else:  # even
        mid1 = sorted_data[n // 2 - 1]
        mid2 = sorted_data[n // 2]
        median_earnings = (mid1 + mid2) / 2

    # Max: iterate to find maximum
    max_earnings = earnings_data[0]
    for value in earnings_data:
        if value > max_earnings:
            max_earnings = value

    # Min: iterate to find minimum
    min_earnings = earnings_data[0]
    for value in earnings_data:
        if value < min_earnings:
            min_earnings = value

    print(f"Earnings Analysis:")
    print(f"Mean: ${mean_earnings:.2f}k")
    print(f"Median: ${median_earnings:.2f}k") 
    print(f"Range: ${min_earnings:.2f}k - ${max_earnings:.2f}k")

if __name__ == "__main__":
    main()
def calculate_series():
    total = 0.0
    for n in range(1, 1000000):
        # n starts at 1, denominator is 2*n - 1 (1, 3, 5, 7, ...)
        # terms alternate sign: n=1 -> + (1), n=2 -> - (1/3), n=3 -> + (1/5)
        denominator = 2 * n - 1
        term = 1.0 / denominator
        if n % 2 == 1:
            total += term
        else:
            total -= term
    
    result = total * 4
    print(f"Result with 1,000,000 terms: {result}")
    return result

if __name__ == "__main__":
    calculate_series()

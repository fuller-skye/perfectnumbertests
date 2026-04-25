import math

def get_divisors(n):
    """Return a sorted list and sum of all divisors of n."""
    if n < 1:
        raise ValueError("n must be a positive integer")
    
    
    divisors = set()
    for i in range(1, int(math.sqrt(n)) + 1):
        if n % i == 0:
            divisors.add(i)
            divisors.add(n // i)
    
    return sorted(divisors)

def perfect_number(n):
    """Check if n is a perfect number."""
    if n < 1:
        raise ValueError("n must be a positive integer")
    
    divisors = get_divisors(n)
    sum_of_divisors = sum(divisors) - n  # Exclude n itself
    return sum_of_divisors == n

def main():
    """Find the divisors and their sum for future testing."""
    for n in range(1, 100000):
        try:
            divisors = get_divisors(n)
            Div = (f"\nDivisors of {n}: {divisors}")
            AddDiv = (f"Sum:   {sum(divisors)}\n")
        except ValueError as e:
            print(f"Invalid input: {e}\n")



if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""
Example Python script to demonstrate debugging in VS Code.
"""

import random
import time
from typing import List, Dict


def calculate_factorial(n: int) -> int:
    """
    Calculate factorial of a number recursively.
    Set a breakpoint here to debug recursion.
    """
    if n <= 1:
        return 1
    result = n * calculate_factorial(n - 1)
    return result


def process_data(data: List[int]) -> Dict[str, float]:
    """
    Process a list of numbers and return statistics.
    Great function to debug step by step.
    """
    if not data:
        return {"error": "Empty data"}
    
    # Set breakpoint here to inspect variables
    total = sum(data)
    count = len(data)
    average = total / count
    
    # Find min and max
    minimum = min(data)
    maximum = max(data)
    
    stats = {
        "total": total,
        "count": count,
        "average": average,
        "minimum": minimum,
        "maximum": maximum
    }
    
    return stats


def generate_random_numbers(count: int, min_val: int = 1, max_val: int = 100) -> List[int]:
    """Generate a list of random numbers."""
    numbers = []
    for i in range(count):
        # Add a small delay to see debugging in action
        time.sleep(0.1)
        number = random.randint(min_val, max_val)
        numbers.append(number)
        print(f"Generated number {i+1}: {number}")
    
    return numbers


def divide_numbers(a: float, b: float) -> float:
    """
    Divide two numbers with error handling.
    Good for testing exception handling in debugger.
    """
    try:
        result = a / b
        return result
    except ZeroDivisionError as e:
        print(f"Error: Cannot divide by zero! {e}")
        raise
    except Exception as e:
        print(f"Unexpected error: {e}")
        raise


def main():
    """Main function to demonstrate various debugging scenarios."""
    print("🐛 VS Code Python Debugging Example")
    print("=" * 50)
    
    # Example 1: Basic debugging with variables
    print("\n1. Factorial calculation:")
    number = 5
    factorial_result = calculate_factorial(number)
    print(f"Factorial of {number} is {factorial_result}")
    
    # Example 2: List processing with breakpoints
    print("\n2. Random number processing:")
    random_data = generate_random_numbers(5, 1, 50)
    stats = process_data(random_data)
    print(f"Statistics: {stats}")
    
    # Example 3: Exception handling
    print("\n3. Division examples:")
    try:
        result1 = divide_numbers(10, 2)
        print(f"10 / 2 = {result1}")
        
        result2 = divide_numbers(10, 0)  # This will cause an exception
        print(f"10 / 0 = {result2}")
    except ZeroDivisionError:
        print("Caught division by zero error!")
    
    # Example 4: Loop debugging
    print("\n4. Loop debugging example:")
    fibonacci_sequence = [0, 1]
    for i in range(8):
        next_fib = fibonacci_sequence[-1] + fibonacci_sequence[-2]
        fibonacci_sequence.append(next_fib)
        print(f"Fibonacci[{i+2}] = {next_fib}")
    
    print(f"\nFibonacci sequence: {fibonacci_sequence}")
    
    print("\n✅ Debugging example completed!")


if __name__ == "__main__":
    main()

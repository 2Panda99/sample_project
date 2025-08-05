#!/usr/bin/env python3
"""
Sample Python script to test VS Code configuration.
"""

import os
import sys
from typing import List, Optional


def greet(name: str, age: Optional[int] = None) -> str:
    """
    Generate a greeting message.
    
    Args:
        name: The person's name
        age: The person's age (optional)
    
    Returns:
        A formatted greeting string
    """
    if age is not None:
        return f"Hello, {name}! You are {age} years old."
    return f"Hello, {name}!"


def process_numbers(numbers: List[int]) -> List[int]:
    """
    Process a list of numbers by doubling each one.
    
    Args:
        numbers: List of integers to process
    
    Returns:
        List of doubled integers
    """
    return [num * 2 for num in numbers]


def main() -> None:
    """Main function to demonstrate the script."""
    print("VS Code Python Configuration Test")
    print("=" * 40)
    
    # Test greeting function
    greeting1 = greet("Alice", 30)
    greeting2 = greet("Bob")
    
    print(greeting1)
    print(greeting2)
    
    # Test number processing
    test_numbers = [1, 2, 3, 4, 5]
    doubled_numbers = process_numbers(test_numbers)
    
    print(f"Original numbers: {test_numbers}")
    print(f"Doubled numbers: {doubled_numbers}")
    
    # Environment info
    print(f"Python version: {sys.version}")
    print(f"Current directory: {os.getcwd()}")


if __name__ == "__main__":
    main()

# My Review of an AI-Generated Function

**The Problem:** I asked an AI to write a function that finds the "Second Largest" number in a list.

**The AI's Code:**
```python

def second_largest(numbers):
    numbers.sort()
    return numbers[-2]

My Critique (Why this is bad):

Efficiency: Using .sort() takes O(n log n) time. For a simple task like this, we should be able to do it in O(n) by just passing through the list once.
The "Duplicate" Trap: If the list is [10, 10, 8], the code returns 10. That’s not the second largest; that's just the same number twice.
Empty Lists: If the list has only 1 element, numbers[-2] will throw an IndexError.


My Practical Solution:

def find_second_largest(nums):
    if len(set(nums)) < 2:
        return None  # Handle cases with no second largest
    first = second = float('-inf')
    for n in nums:
        if n > first:
            second = first
            first = n
        elif n > second and n != first:
            second = n
    return second

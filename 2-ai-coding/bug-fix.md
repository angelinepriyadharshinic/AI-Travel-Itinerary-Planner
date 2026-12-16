# AI Coding – Bug Identification and Fix

## Project
AI Travel Itinerary Planner

## AI-Generated Code

```python
def calculate_total(fees):
    total = 0
    for fee in fees:
        total += fee
    return total
```

## Bug Identified

The function does not validate its input. If invalid data is provided, it may produce unexpected results or errors.

## Corrected Code

```python
def calculate_total(fees):
    if not isinstance(fees, (list, tuple)):
        raise TypeError("Fees must be a list or tuple")

    if any(not isinstance(fee, (int, float)) for fee in fees):
        raise ValueError("Every fee must be numeric")

    return sum(fees)
```

## How I Found the Bug

I checked the function with different inputs, including an empty list and invalid input. This helped identify the missing input validation.

## What I Learned

AI can generate code quickly, but programmers must test the code, identify bugs and understand the corrections.
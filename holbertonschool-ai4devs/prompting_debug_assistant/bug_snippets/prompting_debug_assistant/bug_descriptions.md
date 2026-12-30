## Bug 1 – bug1.py
**Intended Behavior**: Calculate the final price after applying a percentage discount.
**Issue Type**: Syntax error.
**Notes**: Missing colon (`:`) at the end of the `if discount_percent > 100` statement causes a `SyntaxError`.

## Bug 2 – bug2.js
**Intended Behavior**: Return the maximum value from an array of numbers (including negative numbers).
**Issue Type**: Logical error.
**Notes**: `max` is initialized to `0`, so when all numbers in the array are negative, the function incorrectly returns `0` instead of `-3`.

## Bug 3 – bug3.py
**Intended Behavior**: Compute the average score from a list of student dictionaries.
**Issue Type**: Runtime exception.
**Notes**: Raises a `ZeroDivisionError` when passed an empty list because `count` remains `0` at division time.

## Bug 4 – bug4.c
**Intended Behavior**: Sum all 5 elements of an integer array and print the total.
**Issue Type**: Off-by-one error.
**Notes**: The loop condition `i <= 5` accesses `scores[5]`, which is out of bounds for an array of size 5 (valid indices are `0` to `4`).

## Bug 5 – bug5.js
**Intended Behavior**: Sort an array of product prices in ascending numeric order.
**Issue Type**: Misuse of data types or libraries.
**Notes**: `Array.prototype.sort()` without a comparator function sorts elements as strings lexicographically, producing `[100, 1000, 15, 20, 5]`.
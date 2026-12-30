## Bug 1 – bug1.py
**Intended Behavior**: Return the last `n` items of a list.  
**Issue Type**: Off-by-one error.  
**Notes**: The loop starts at `start_index + 1` instead of `start_index`, dropping the first element of the slice and failing when `n == len(items)`.

## Bug 2 – bug2.js
**Intended Behavior**: Calculate and print the total price of items in a shopping cart including tax.  
**Issue Type**: Syntax error.  
**Notes**: The `calculateTotal` function is missing its closing curly brace `}`.

## Bug 3 – bug3.py
**Intended Behavior**: Compute the average score for each student in a list of dictionaries.  
**Issue Type**: Runtime exception.  
**Notes**: Raises a `ZeroDivisionError` when a student has an empty `scores` list (e.g., `"Bob"`).

## Bug 4 – bug4.js
**Intended Behavior**: Sort an array of numbers in ascending order and return the median value.  
**Issue Type**: Misuse of data types or libraries.  
**Notes**: Calling `.sort()` without a numeric comparator sorts numbers lexicographically as strings (`[10, 18, 2, 35, 4]`), producing the wrong median.

## Bug 5 – bug5.c
**Intended Behavior**: Determine whether a given year is a leap year.  
**Issue Type**: Logical error.  
**Notes**: The condition only checks `year % 4 == 0` and omits the Gregorian century rules (`year % 100 != 0 || year % 400 == 0`), so `1900` is incorrectly flagged as a leap year.


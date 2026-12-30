## Bug 1 – bug1.py
**AI Diagnosis**: In get_last_n_items, the loop starts at start_index + 1 instead of start_index.
**Suggested Fix**: Remove the + 1 from range() and clamp start_index to 0 using max(0, ...) to handle cases where n is larger than the list.
**Alternative Fixes Tested**: In Python, you can also do this in a single line using negative list slicing (return items[-n:]).
**Result**: Fixed. Returns ['c', 'd', 'e'] for n=3 and ['a', 'b', 'c', 'd', 'e'] for n=5.

## Bug 2 – bug2.js
**AI Diagnosis**: The calculateTotal function is missing its closing curly brace }, causing a SyntaxError.
**Suggested Fix**: Add the missing } after return Number(total.toFixed(2)); to properly close the function body.
**Alternative Fixes Tested**: Use Array.prototype.reduce() to compute subtotal in a more concise function body.
**Result**: Fixed. Runs without errors and prints Total: 33.48.

## Bug 3 – bug3.py
**AI Diagnosis**: sum(scores) / len(scores) raises a ZeroDivisionError when a student has an empty scores list.
**Suggested Fix**: Check if not scores: before dividing and assign 0 or None for that student's average.
**Alternative Fixes Tested**: Wrap the division in a try/except ZeroDivisionError block to handle empty lists.
**Result**: Fixed. Runs cleanly without crashing for all students including Bob.

## Bug 4 – bug4.js
**AI Diagnosis**: Calling .sort() without a comparator sorts numbers lexicographically as strings instead of numerically.
**Suggested Fix**: Pass a numeric comparator function to .sort(): [...numbers].sort((a, b) => a - b).
**Alternative Fixes Tested**: Use Float64Array or Int32Array .sort() which sorts numerically by default.
**Result**: Fixed. Sorts to [2, 4, 10, 18, 35] and prints Median: 10.

## Bug 5 – bug5.c
**AI Diagnosis**: is_leap_year only checks year % 4 == 0 and omits the century year exceptions, misclassifying 1900 as a leap year.
**Suggested Fix**: Update the condition to (year % 4 == 0 && year % 100 != 0) || (year % 400 == 0).
**Alternative Fixes Tested**: Use nested if/else if/else statements checking divisibility by 400, 100, and 4.
**Result**: Fixed. Correctly outputs 1900: Not leap, 2000: Leap, 2024: Leap, 2025: Not leap.

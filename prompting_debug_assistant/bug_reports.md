# Bug Reports

## Bug Report – bug1.py
- **File Name**: `bug1.py`
- **Summary**: Off-by-one error in loop range when retrieving the last `n` items of a list.
- **Root Cause**: The `for` loop started at `start_index + 1` instead of `start_index`, causing the first item of the expected slice to be skipped (returning $n - 1$ items instead of $n$).
- **Resolution**:
  - *AI Suggestion*: Identified the off-by-one error in the `range()` call and recommended starting the loop at `start_index`.
  - *Manual Edit*: Verified the output with test cases (`n = 3` and `n = 5`) and confirmed the boundary condition `max(0, len(items) - n)` handles cases where `n` exceeds the list length.
- **Before / After**:
  ```python
  # Before
  for i in range(start_index+1, len(items)):
      result.append(items[i])

  # After
  for i in range(start_index, len(items)):
      result.append(items[i])
  ```
- **Lesson Learned**: Always double-check loop boundaries and off-by-one conditions, and verify outputs against the exact expected count using edge cases.

---

## Bug Report – bug2.js
- **File Name**: `bug2.js`
- **Summary**: Syntax error due to a missing closing curly brace in `calculateTotal`.
- **Root Cause**: The closing brace `}` at the end of the `calculateTotal` function body was omitted, causing the rest of the script to be parsed as part of the function or triggering an unexpected end-of-input error.
- **Resolution**:
  - *AI Suggestion*: Flagged the unclosed function block and suggested inserting the missing `}` after the `return` statement.
  - *Manual Edit*: Removed the inline bug comment and ran the script to confirm the total calculation executes cleanly.
- **Before / After**:
  ```javascript
  // Before
      return Number(total.toFixed(2));
  // Bug: missing closing curly brace for calculateTotal

  // After
      return Number(total.toFixed(2));
  }
  ```
- **Lesson Learned**: Use a linter or an editor with bracket-matching/auto-closing features to catch syntax errors like missing braces immediately.

---

## Bug Report – bug3.py
- **File Name**: `bug3.py`
- **Summary**: Unhandled `ZeroDivisionError` when calculating the average for a student with an empty scores list.
- **Root Cause**: `sum(scores) / len(scores)` executes unconditionally without checking if `scores` is empty (`len(scores) == 0`).
- **Resolution**:
  - *AI Suggestion*: Recommended adding a guard clause (`if not scores:`) to handle empty lists safely before performing division.
  - *Manual Edit*: Chose `0` as the default fallback value for students with no scores and removed the inline bug comment.
- **Before / After**:
  ```python
  # Before
  # Bug: ZeroDivisionError when a student has an empty scores list
  avg = sum(scores) / len(scores)
  averages[name] = round(avg, 2)

  # After
  if not scores:
      averages[name] = 0
  else:
      avg = sum(scores) / len(scores)
      averages[name] = round(avg, 2)
  ```
- **Lesson Learned**: Always guard division operations against zero denominators and explicitly define how empty collections should be handled.

---

## Bug Report – bug4.js
- **File Name**: `bug4.js`
- **Summary**: Incorrect median calculation due to lexicographical (string) sorting of numbers.
- **Root Cause**: JavaScript's `Array.prototype.sort()` converts elements to strings by default when no comparator function is provided, causing `"10"` to be sorted before `"2"`.
- **Resolution**:
  - *AI Suggestion*: Suggested passing a numeric comparator function `(a, b) => a - b` to `.sort()` for proper ascending numerical order.
  - *Manual Edit*: Verified the sorted order and median output on `[10, 2, 35, 4, 18]` (now yielding `10` instead of `2`) and removed the bug comment.
- **Before / After**:
  ```javascript
  // Before
  // Bug: Array.prototype.sort() sorts elements as strings by default (e.g. 10 comes before 2)
  const sorted = [...numbers].sort();

  // After
  const sorted = [...numbers].sort((a, b) => a - b);
  ```
- **Lesson Learned**: Never rely on default `.sort()` behavior for numeric arrays in JavaScript; always provide an explicit comparator function.

---

## Bug Report – bug5.c
- **File Name**: `bug5.c`
- **Summary**: Incorrect leap year logic that falsely identifies century years not divisible by $400$ (e.g., $1900$) as leap years.
- **Root Cause**: The function only checked `year % 4 == 0`, missing the Gregorian calendar exception for years divisible by $100$ unless they are also divisible by $400$.
- **Resolution**:
  - *AI Suggestion*: Proposed updating the conditional expression to `(year % 4 == 0 && year % 100 != 0) || (year % 400 == 0)`.
  - *Manual Edit*: Removed the bug comment and tested against representative years ($1900$, $2000$, $2024$, $2025$) to confirm accurate classification.
- **Before / After**:
  ```c
  // Before
  /* Bug: missing exception for century years not divisible by 400 (e.g., 1900) */
  if (year % 4 == 0) {
      return 1;
  }

  // After
  if ((year % 4 == 0 && year % 100 != 0) || (year % 400 == 0)) {
      return 1;
  }
  ```
- **Lesson Learned**: Always verify domain-specific rules (like calendar calculations) against all known exceptions and boundary cases.
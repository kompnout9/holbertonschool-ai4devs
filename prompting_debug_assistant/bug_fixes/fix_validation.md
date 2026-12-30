# Fix Validation Report

## Test Environment
- **Python**: `python3` (Python 3.x)
- **JavaScript**: `node` (Node.js)
- **C**: `gcc`

---

## Bug 1 – `bug1_fixed.py`
**Issue Fixed**: Off-by-one error in `get_last_n_items` loop start index.  
**Test Command**: `python3 bug_snippets/bug1_fixed.py`

### Test 1.1 – Standard slice (`n < len(items)`)
- **Input**: `items = ["a", "b", "c", "d", "e"]`, `n = 3`
- **Expected Output**: `['c', 'd', 'e']`
- **Actual Output**: `['c', 'd', 'e']`
- **Confirmation**: ✔

### Test 1.2 – Boundary case (`n == len(items)`)
- **Input**: `items = ["a", "b", "c", "d", "e"]`, `n = 5`
- **Expected Output**: `['a', 'b', 'c', 'd', 'e']`
- **Actual Output**: `['a', 'b', 'c', 'd', 'e']`
- **Confirmation**: ✔

### Test 1.3 – Edge case (`n > len(items)` and `n <= 0`)
- **Input**: `items = ["a", "b"]`, `n = 5` / `n = 0`
- **Expected Output**: `['a', 'b']` / `[]`
- **Actual Output**: `['a', 'b']` / `[]`
- **Confirmation**: ✔

**Fix Status**: ✔ Confirmed fixed — all test cases pass and match expected outputs without skipping the first element or raising an `IndexError`.

---

## Bug 2 – `bug2_fixed.js`
**Issue Fixed**: Missing closing curly brace `}` in `calculateTotal` (`SyntaxError`).  
**Test Command**: `node bug_snippets/bug2_fixed.js`

### Test 2.1 – Standard cart with tax
- **Input**: `cart = [{ name: "Book", price: 12.5, quantity: 2 }, { name: "Pen", price: 1.5, quantity: 4 }]`, `taxRate = 0.08`
- **Expected Output**: `Total: 33.48`
- **Actual Output**: `Total: 33.48`
- **Confirmation**: ✔

### Test 2.2 – Empty cart / zero tax
- **Input**: `cart = []`, `taxRate = 0`
- **Expected Output**: `Total: 0`
- **Actual Output**: `Total: 0`
- **Confirmation**: ✔

**Fix Status**: ✔ Confirmed fixed — file parses with zero syntax errors and returns exact totals rounded to 2 decimal places.

---

## Bug 3 – `bug3_fixed.py`
**Issue Fixed**: `ZeroDivisionError` when a student has an empty `scores` list.  
**Test Command**: `python3 bug_snippets/bug3_fixed.py`

### Test 3.1 – Mixed non-empty and empty score lists
- **Input**: `[{"name": "Alice", "scores": [90, 85, 92]}, {"name": "Bob", "scores": []}, {"name": "Charlie", "scores": [78, 81, 79]}]`
- **Expected Output**: `{'Alice': 89.0, 'Bob': 0, 'Charlie': 79.33}`
- **Actual Output**: `{'Alice': 89.0, 'Bob': 0, 'Charlie': 79.33}`
- **Confirmation**: ✔

### Test 3.2 – Single student with empty scores
- **Input**: `[{"name": "Dana", "scores": []}]`
- **Expected Output**: `{'Dana': 0}`
- **Actual Output**: `{'Dana': 0}`
- **Confirmation**: ✔

**Fix Status**: ✔ Confirmed fixed — no runtime exception is raised on empty lists; all valid averages remain accurate.

---

## Bug 4 – `bug4_fixed.js`
**Issue Fixed**: Lexicographical sorting of numbers via `.sort()` without a comparator.  
**Test Command**: `node bug_snippets/bug4_fixed.js`

### Test 4.1 – Odd-length numeric array
- **Input**: `[10, 2, 35, 4, 18]`
- **Expected Output**: `Median: 10`
- **Actual Output**: `Median: 10`
- **Confirmation**: ✔

### Test 4.2 – Even-length numeric array & empty array
- **Input**: `[10, 2, 35, 4]` / `[]`
- **Expected Output**: `7` / `null`
- **Actual Output**: `7` / `null`
- **Confirmation**: ✔

**Fix Status**: ✔ Confirmed fixed — numbers are sorted numerically (`[2, 4, 10, 18, 35]`) and median is computed accurately for odd, even, and empty arrays.

---

## Bug 5 – `bug5_fixed.c`
**Issue Fixed**: Missing Gregorian century-year rules in `is_leap_year`.  
**Test Command**: `gcc bug_snippets/bug5_fixed.c -o bug5_fixed && ./bug5_fixed`

### Test 5.1 – Century non-leap year
- **Input**: `1900`
- **Expected Output**: `1900: Not leap`
- **Actual Output**: `1900: Not leap`
- **Confirmation**: ✔

### Test 5.2 – Century leap year
- **Input**: `2000`
- **Expected Output**:

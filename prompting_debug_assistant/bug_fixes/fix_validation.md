# Fix Validation Report

## Test Environment
- **Python**: `python3` (Python 3.x)
- **JavaScript**: `node` (Node.js)
- **C**: `gcc`

---

## Bug 1 – `bug1_fixed.py`
- **Status**: ✔ Confirmed fixed
- **Test Command**: `python3 bug_snippets/bug1_fixed.py`
- **Input**: `["a", "b", "c", "d", "e"]`, `n=3` and `n=5`
- **Expected Output**:
  ```text
  Last 3: ['c', 'd', 'e']
  Last 5: ['a', 'b', 'c', 'd', 'e']
  ```
- **Actual Output**:
  ```text
  Last 3: ['c', 'd', 'e']
  Last 5: ['a', 'b', 'c', 'd', 'e']
  ```
- **Validation Note**: Loop starts at `max(0, len(items) - n)` without skipping the first element, including when `n == len(items)`.

---

## Bug 2 – `bug2_fixed.js`
- **Status**: ✔ Confirmed fixed
- **Test Command**: `node bug_snippets/bug2_fixed.js`
- **Input**: `[{ name: "Book", price: 12.5, quantity: 2 }, { name: "Pen", price: 1.5, quantity: 4 }]`, `taxRate=0.08`
- **Expected Output**:
  ```text
  Total: 33.48
  ```
- **Actual Output**:
  ```text
  Total: 33.48
  ```
- **Validation Note**: Added the missing closing brace `}` to resolve the `SyntaxError` and properly close `calculateTotal`.

---

## Bug 3 – `bug3_fixed.py`
- **Status**: ✔ Confirmed fixed
- **Test Command**: `python3 bug_snippets/bug3_fixed.py`
- **Input**: `[{"name": "Alice", "scores": [90, 85, 92]}, {"name": "Bob", "scores": []}, {"name": "Charlie", "scores": [78, 81, 79]}]`
- **Expected Output**:
  ```text
  {'Alice': 89.0, 'Bob': 0, 'Charlie': 79.33}
  ```
- **Actual Output**:
  ```text
  {'Alice': 89.0, 'Bob': 0, 'Charlie': 79.33}
  ```
- **Validation Note**: Empty `scores` list is handled before division, preventing `ZeroDivisionError`.

---

## Bug 4 – `bug4_fixed.js`
- **Status**: ✔ Confirmed fixed
- **Test Command**: `node bug_snippets/bug4_fixed.js`
- **Input**: `[10, 2, 35, 4, 18]`
- **Expected Output**:
  ```text
  Median: 10
  ```
- **Actual Output**:
  ```text
  Median: 10
  ```
- **Validation Note**: Numeric comparator `(a, b) => a - b` sorts the values as `[2, 4, 10, 18, 35]`, returning the correct median.

---

## Bug 5 – `bug5_fixed.c`
- **Status**: ✔ Confirmed fixed
- **Test Command**: `gcc bug_snippets/bug5_fixed.c -o bug5_fixed && ./bug5_fixed`
- **Input**: `{1900, 2000, 2024, 2025}`
- **Expected Output**:
  ```text
  1900: Not leap
  2000: Leap
  2024: Leap
  2025: Not leap
  ```
- **Actual Output**:
  ```text
  1900: Not leap
  2000: Leap
  2024: Leap
  2025: Not leap
  ```
- **Validation Note**: Century-year rules (`year % 100 != 0 || year % 400 == 0`) are applied so `1900` is correctly flagged as not a leap year.

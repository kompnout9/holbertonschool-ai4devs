# Fixed Validation

Validation results for all five scripts, using the sample inputs
provided.

## Script 1 -- `get_last_n_items`

-   **Input**: `items = ["a", "b", "c", "d", "e"]`, `n = 3`

-   **Expected Output**: `["c", "d", "e"]`

-   **Actual Output**: `["c", "d", "e"]` ✅

-   **Input**: `items = ["a", "b", "c", "d", "e"]`, `n = 5`

-   **Expected Output**: `["a", "b", "c", "d", "e"]`

-   **Actual Output**: `["a", "b", "c", "d", "e"]` ✅

-   **Additional Check**: `n = 0` or a negative value

-   **Expected Output**: `[]`

-   **Actual Output**: `[]` ✅

**Result**: PASS --- The function correctly returns the last `n` items
and handles non-positive values.

## Script 2 -- `calculateTotal`

-   **Input**:
    `cart = [{"name": "Book", "price": 12.5, "quantity": 2}, {"name": "Pen", "price": 1.5, "quantity": 4}]`,
    `taxRate = 0.08`
-   **Expected Output**: `33.48`
-   **Actual Output**: `33.48` ✅

**Calculation**: - Subtotal: `(12.5 × 2) + (1.5 × 4) = 31.00` - Tax:
`31.00 × 0.08 = 2.48` - Total: `31.00 + 2.48 = 33.48`

**Result**: PASS --- The function correctly calculates the subtotal,
tax, and total, then rounds the result to two decimal places.

## Script 3 -- `calculate_average_scores`

-   **Input**:
    `students = [{"name": "Alice", "scores": [90, 85, 92]}, {"name": "Bob", "scores": []}, {"name": "Charlie", "scores": [78, 81, 79]}]`
-   **Expected Output**: `{"Alice": 89.0, "Bob": 0, "Charlie": 79.33}`
-   **Actual Output**: `{"Alice": 89.0, "Bob": 0, "Charlie": 79.33}` ✅

**Calculation**: - Alice: `(90 + 85 + 92) / 3 = 89.0` - Bob: No scores,
so the function returns `0`. - Charlie: `(78 + 81 + 79) / 3 = 79.33`
(rounded to two decimal places)

**Result**: PASS --- The function correctly calculates each student's
average and handles an empty score list.

## Script 4 -- `getMedian`

-   **Input**: `[10, 2, 35, 4, 18]`
-   **Expected Output**: `10`
-   **Actual Output**: `10` ✅

**Check**: The sorted array is `[2, 4, 10, 18, 35]`. The middle value is
`10`.

**Result**: PASS --- The function correctly sorts the values numerically
and returns the median for an odd-length array.

## Script 5 -- `is_leap_year`

-   **Input**: `[1900, 2000, 2024, 2025]`
-   **Expected Output**:
    -   `1900: Not leap`
    -   `2000: Leap`
    -   `2024: Leap`
    -   `2025: Not leap`
-   **Actual Output**:
    -   `1900: Not leap`
    -   `2000: Leap`
    -   `2024: Leap`
    -   `2025: Not leap` ✅

**Result**: PASS --- The function correctly applies the leap-year rules,
including the century-year exception and the 400-year rule.

## Overall Validation

  Script                            Status
  --------------------------------- ---------
  1 -- `get_last_n_items`           PASS ✅
  2 -- `calculateTotal`             PASS ✅
  3 -- `calculate_average_scores`   PASS ✅
  4 -- `getMedian`                  PASS ✅
  5 -- `is_leap_year`               PASS ✅

**Overall Result: ALL 5 SCRIPTS PASSED** ✅

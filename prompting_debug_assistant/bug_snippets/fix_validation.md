## Bug 1 – bug1_fixed.py
- **Input**: `["a", "b", "c", "d", "e"]`, `n=3` (and `n=5`)  
- **Expected Output**: `['c', 'd', 'e']` (and `['a', 'b', 'c', 'd', 'e']`)  
- **Actual Output**: `['c', 'd', 'e']` (and `['a', 'b', 'c', 'd', 'e']`) ✅

## Bug 2 – bug2_fixed.js
- **Input**: `[{ name: "Book", price: 12.5, quantity: 2 }, { name: "Pen", price: 1.5, quantity: 4 }]`, `taxRate=0.08`  
- **Expected Output**: `Total: 33.48`  
- **Actual Output**: `Total: 33.48` ✅

## Bug 3 – bug3_fixed.py
- **Input**: `[{"name": "Alice", "scores": [90, 85, 92]}, {"name": "Bob", "scores": []}, {"name": "Charlie", "scores": [78, 81, 79]}]`  
- **Expected Output**: `{'Alice': 89.0, 'Bob': 0, 'Charlie': 79.33}`  
- **Actual Output**: `{'Alice': 89.0, 'Bob': 0, 'Charlie': 79.33}` ✅

## Bug 4 – bug4_fixed.js
- **Input**: `[10, 2, 35, 4, 18]`  
- **Expected Output**: `Median: 10`  
- **Actual Output**: `Median: 10` ✅

## Bug 5 – bug5_fixed.c
- **Input**: `{1900, 2000, 2024, 2025}`  
- **Expected Output**: `1900: Not leap`, `2000: Leap`, `2024: Leap`, `2025: Not leap`  
- **Actual Output**: `1900: Not leap`, `2000: Leap`, `2024: Leap`, `2025: Not leap` ✅

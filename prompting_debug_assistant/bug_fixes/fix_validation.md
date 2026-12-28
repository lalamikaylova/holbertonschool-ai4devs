## Bug 1 – bug1_fixed.py
- **Input**: [1,2,3,4,5], n=3
- **Expected Output**: [3,4,5]
- **Actual Output**: [3,4,5] ✅
- **Notes**: Handled `n <= 0` and `n >= len(items)` edge cases.

## Bug 2 – bug2_fixed.js
- **Input**: price=100, discountPercent=15
- **Expected Output**: 85
- **Actual Output**: 85 ✅
- **Notes**: Replaced string concatenation with `Number(finalPrice.toFixed(2))`.

## Bug 3 – bug3_fixed.py
- **Input**: [{"name": "Ali", "scores": [80, 90, 85]}, {"name": "Leyla", "scores": []}]
- **Expected Output**: {"Ali": 85.0, "Leyla": 0.0}
- **Actual Output**: {"Ali": 85.0, "Leyla": 0.0} ✅
- **Notes**: Guarded against empty `scores` lists to prevent `ZeroDivisionError`.

## Bug 4 – bug4_fixed.c
- **Input**: "Hello, Holberton!" into buffer[32]
- **Expected Output**: Hello, Holberton!
- **Actual Output**: Hello, Holberton! ✅
- **Notes**: Added `dest_size` bounds check and explicit null terminator `'\0'`.

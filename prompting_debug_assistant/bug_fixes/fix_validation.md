# Fix Validation Log

## Bug 1 – bug1_fixed.py
- **Test 1 (Normal)**: Input `[1,2,3,4,5]`, `n=3` | Expected `[3, 4, 5]` | Actual `[3, 4, 5]` | ✔ Works as expected
- **Test 2 (Full slice)**: Input `[1,2,3,4,5]`, `n=5` | Expected `[1, 2, 3, 4, 5]` | Actual `[1, 2, 3, 4, 5]` | ✔ Works as expected
- **Test 3 (Zero/Negative)**: Input `[1,2,3,4,5]`, `n=0`, `n=-1` | Expected `[]` | Actual `[]` | ✔ Works as expected
- **Result**: ✔ Verified with `python3 bug1_fixed.py` (all assertions passed).

## Bug 2 – bug2_fixed.js
- **Test 1 (Normal)**: Input `price=100`, `discountPercent=15` | Expected `85` | Actual `85` | ✔ Works as expected
- **Test 2 (Decimal)**: Input `price=59.99`, `discountPercent=15` | Expected `50.99` | Actual `50.99` | ✔ Works as expected
- **Test 3 (Invalid type)**: Input `price="100"`, `discountPercent=15` | Expected `null` | Actual `null` | ✔ Works as expected
- **Result**: ✔ Verified with `node bug2_fixed.js`.

## Bug 3 – bug3_fixed.py
- **Test 1 (Normal)**: Input `[{"name": "Ali", "scores": [80, 90, 85]}]` | Expected `{"Ali": 85.0}` | Actual `{"Ali": 85.0}` | ✔ Works as expected
- **Test 2 (Empty list)**: Input `[{"name": "Leyla", "scores": []}]` | Expected `{"Leyla": 0.0}` | Actual `{"Leyla": 0.0}` | ✔ Works as expected
- **Result**: ✔ Verified with `python3 bug3_fixed.py` (all assertions passed).

## Bug 4 – bug4_fixed.c
- **Test 1 (Normal)**: Input `"Hello, Holberton!"` into `buffer[32]` | Expected `Hello, Holberton!` | Actual `Hello, Holberton!` | ✔ Works as expected
- **Test 2 (Bounds/Null)**: Input `dest_size=0` or `dest=NULL` | Expected safe return | Actual safe return | ✔ Works as expected
- **Result**: ✔ Verified with `gcc -Wall -Wextra -Werror -o bug4_fixed bug4_fixed.c && ./bug4_fixed`.

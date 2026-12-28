# Structured Bug Reports

## Bug Report – bug1.py
- **File Name**: `prompting_debug_assistant/bug_snippets/bug1.py` (fixed: `prompting_debug_assistant/bug_fixes/bug1_fixed.py`)
- **Summary**: Off-by-one error in slicing when retrieving the last `n` items from a list.
- **Root Cause**: The loop/slice started at `len(items) - n - 1`, shifting the window one element too far left and failing on edge cases such as `n == len(items)`.
- **Resolution**: AI identified the off-by-one offset; manually replaced with bounds checks (`n <= 0`, `n >= len(items)`) and `items[-n:]` slicing.
  - Before: `start = len(items) - n - 1`
  - After: `return items[-n:]` (with `n <= 0` and `n >= len(items)` guards)
- **Lessons Learned**: Always test boundary inputs (`0`, negative values, and exact list length) for slice logic.

## Bug Report – bug2.js
- **File Name**: `prompting_debug_assistant/bug_snippets/bug2.js` (fixed: `prompting_debug_assistant/bug_fixes/bug2_fixed.js`)
- **Summary**: Type coercion / string concatenation bug in discount calculation.
- **Root Cause**: `finalPrice.toFixed(2) + discountPercent` concatenated a formatted string with a number instead of returning the discounted price.
- **Resolution**: AI flagged the `+` operator coercion; manually changed the return value to `Number(finalPrice.toFixed(2))`.
  - Before: `return finalPrice.toFixed(2) + discountPercent;`
  - After: `return Number(finalPrice.toFixed(2));`
- **Lessons Learned**: Verify return types explicitly in JavaScript, especially when mixing formatting methods with arithmetic operators.

## Bug Report – bug3.py
- **File Name**: `prompting_debug_assistant/bug_snippets/bug3.py` (fixed: `prompting_debug_assistant/bug_fixes/bug3_fixed.py`)
- **Summary**: Unhandled `ZeroDivisionError` when computing average scores for an empty list.
- **Root Cause**: `sum(scores) / len(scores)` did not guard against `len(scores) == 0`.
- **Resolution**: AI suggested an empty-list guard; manually added `student.get("scores", [])` and defaulted empty score lists to `0.0`.
  - Before: `totals[name] = sum(scores) / len(scores)`
  - After: `totals[name] = sum(scores) / len(scores) if scores else 0.0`
- **Lessons Learned**: Guard divisions and aggregations against empty collections and missing keys.

## Bug Report – bug4.c
- **File Name**: `prompting_debug_assistant/bug_snippets/bug4.c` (fixed: `prompting_debug_assistant/bug_fixes/bug4_fixed.c`)
- **Summary**: Missing null terminator and lack of destination buffer bounds checking in C string copy.
- **Root Cause**: `copy_greeting` copied characters from `src` into `dest` without writing `'\0'` or checking `dest_size`.
- **Resolution**: AI pointed out the missing terminator; manually updated the signature to accept `dest_size`, added `NULL`/zero guards, bounded the copy loop, and appended `'\0'`.
  - Before: `while (src[i] != '\0') { dest[i] = src[i]; i++; }`
  - After: bounded copy loop with `dest[i] = '\0';`
- **Lessons Learned**: Always enforce buffer capacities and explicit null termination in C string utilities.

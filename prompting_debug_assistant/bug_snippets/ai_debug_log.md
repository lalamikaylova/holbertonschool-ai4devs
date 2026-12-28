## Bug 1 – bug1.py
**AI Diagnosis**: The loop starts at `len(items) - n - 1`, which shifts the slice one item too far to the left and fails when `n == len(items)`.
**Suggested Fix**: Change to `items[len(items) - n:]` (with a guard for `n <= 0`).
**Alternative Fixes Tested**: Tested `max(0, len(items) - n)` slice; returns the same expected items.
**Result**: Fix works as expected.

## Bug 2 – bug2.js
**AI Diagnosis**: `finalPrice.toFixed(2) + discountPercent` concatenates a string with a number instead of returning the discounted price.
**Suggested Fix**: Return `Number(finalPrice.toFixed(2))` (or formatted price without appending `discountPercent`).
**Alternative Fixes Tested**: Tested `finalPrice.toFixed(2)` alone; returns formatted string cleanly.
**Result**: Fix works as expected.

## Bug 3 – bug3.py
**AI Diagnosis**: `sum(scores) / len(scores)` raises `ZeroDivisionError` when `scores` is empty.
**Suggested Fix**: Check `if not scores` before dividing and assign `0.0` (or `0`).
**Alternative Fixes Tested**: Tested returning `None` for empty lists; `0.0` matched the summary format better.
**Result**: Fix works as expected.

## Bug 4 – bug4.c
**AI Diagnosis**: `copy_greeting` copies characters into `dest` without writing the null terminator `'\0'`.
**Suggested Fix**: Add `dest[i] = '\0';` after the loop and ensure `dest` has enough space.
**Alternative Fixes Tested**: Tested `snprintf(dest, size, "%s", src)`; prevents buffer overflow safely.
**Result**: Fix works as expected.

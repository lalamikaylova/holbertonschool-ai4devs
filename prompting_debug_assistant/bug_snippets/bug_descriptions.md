## Bug 1 – bug1.py
**Intended Behavior**: Return the last n items of a list.
**Issue Type**: Off-by-one error.
**Notes**: `start = len(items) - n - 1` shifts the window one element too far left.

## Bug 2 – bug2.js
**Intended Behavior**: Return the discounted price as a formatted numeric value.
**Issue Type**: Misuse of data types / logical error.
**Notes**: Appends `discountPercent` as a string onto the formatted price.

## Bug 3 – bug3.py
**Intended Behavior**: Compute each student's average score, handling empty score lists safely.
**Issue Type**: Runtime exception.
**Notes**: Raises `ZeroDivisionError` when `scores` is empty.

## Bug 4 – bug4.c
**Intended Behavior**: Copy a greeting string into `dest` as a valid null-terminated C string.
**Issue Type**: Logical error / missing null terminator.
**Notes**: `dest` is not terminated with `'\0'`, causing undefined behavior when printed.

# Reflection on AI-Assisted Debugging

## Introduction
In the **Prompting Debug Assistant** project, I investigated four buggy code snippets across Python, JavaScript, and C (`bug1.py`, `bug2.js`, `bug3.py`, and `bug4.c`), logged AI diagnoses in `ai_debug_log.md`, validated fixes in `bug_fixes/` with `fix_validation.md`, and documented root causes in `bug_reports.md`. The goal was to evaluate where AI accelerates debugging and where human engineering discipline remains indispensable.

## AI Strengths
AI performed strongest on syntactic, idiomatic, and textbook defect patterns. For `bug3.py`, it immediately flagged the missing guard before division (`ZeroDivisionError` on empty score lists), turning `- totals[name] = sum(scores) / len(scores)` into `+ totals[name] = sum(scores) / len(scores) if scores else 0.0`. For `bug2.js`, it quickly spotted type coercion from mixing string formatting with arithmetic (`finalPrice.toFixed(2) + discountPercent`). In `ai_debug_log.md`, AI also provided clear starting hypotheses for slicing and buffer management, which reduced initial triage time when moving between three languages in a single session.

## AI Weaknesses
AI showed clear limitations around edge-case completeness, strict specification adherence, and verification context. For `bug1.py`, surface-level slice suggestions needed explicit checks for `n <= 0`, negative values, and `n >= len(items)`. For `bug4.c`, generic advice risked overlooking strict compiler flags (`-Wall -Wextra -Werror`), buffer capacity checks, and explicit null termination (`'\0'`). Furthermore, iterative validation showed that AI-style summaries can drift from exact grading expectations unless checked against concrete inputs, outputs, and pass/fail evidence.

## Human Role
Human intuition and verification were decisive at every stage. Deciding whether an empty score list should return `0.0` instead of `None`, enforcing `dest_size` bounds in C (`dest[i] = '\0';`), and structuring reproducible test cases in `fix_validation.md` required product and systems judgment rather than autocomplete. Manual review also caught path mistakes (such as keeping `bug_fixes/` separate from `bug_snippets/`) and ensured every fix matched the project's actual constraints.

## Conclusion
Overall, AI made the debugging workflow **faster** for hypothesis generation and boilerplate drafting, but **slower** when treated as an unverified authority that required repeated re-prompting and cleanup. My trust level in AI suggestions is **conditional**: treat outputs as draft hypotheses, inspect diffs line by line, and always validate with real execution and edge-case tests. In real-world debugging, AI works best as a fast co-pilot—accountability for correctness still belongs to the engineer.

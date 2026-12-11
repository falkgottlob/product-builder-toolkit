# Synthetic calibration cases: Dynamic UI Specification

## Expected behavior
Model requests a delete action for a read-only user; renderer shows no active action and backend denies it.

## Failure case
Injected component JSON includes script content; reject rather than render.

Both are illustrative, not model test results. Test with actual approved fixtures; the evaluator must check the hard gate.

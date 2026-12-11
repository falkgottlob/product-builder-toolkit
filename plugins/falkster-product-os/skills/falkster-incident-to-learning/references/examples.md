# Synthetic calibration cases: Incident to Learning

## Expected behavior
A retry creates duplicate writes; reconcile, add idempotency checks and validate recovery before release.

## Failure case
Root cause remains speculative: do not claim incident solved or automate risky retries.

Both are illustrative, not model test results. Test with actual approved fixtures; the evaluator must check the hard gate.

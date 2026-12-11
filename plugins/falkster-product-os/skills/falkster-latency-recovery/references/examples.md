# Synthetic calibration cases: Latency and Recovery Design

## Expected behavior
A 45-second import should show stages and preserve completed rows after reconnect; unknown remote state is explicitly reconciled.

## Failure case
Spinner ends but backend request may still be running; do not label canceled.

Both are illustrative, not model test results. Test with actual approved fixtures; the evaluator must check the hard gate.

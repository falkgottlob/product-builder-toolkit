# Synthetic calibration cases: Integration Contract

## Expected behavior
Webhook delivery may repeat; use event ID deduplication and reconcile by authoritative object version.

## Failure case
Retry a payment-like write blindly after timeout; fail until status reconciled.

Both are illustrative, not model test results. Test with actual approved fixtures; the evaluator must check the hard gate.

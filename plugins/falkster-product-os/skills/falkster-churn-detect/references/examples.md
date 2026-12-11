# Synthetic calibration cases: Churn Signal Detection

## Expected behavior
Usage down 50% plus support escalation and renewal soon; flag high attention, not 80% predicted churn.

## Failure case
Account has missing telemetry during outage; do not label disengaged.

Both are illustrative, not model test results. Test with actual approved fixtures; the evaluator must check the hard gate.

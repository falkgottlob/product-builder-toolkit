# Synthetic calibration cases: Enterprise Go-live

## Expected behavior
An ERP integration moves through read-only, dry run and approved write stages with reconciliation.

## Failure case
Sales claims production write access but only sandbox read was tested: hold before rollout.

Both are illustrative, not model test results. Test with actual approved fixtures; the evaluator must check the hard gate.

# Offline calculations

Run from the skill folder. No network or writes. Only use authorized aggregate data; verify period, cohort, currency and cost basis first. Numeric output values are strings for decimal precision; undefined values are null.

- `echo '{"eligible":100,"exposed":60,"successful":20,"repeat_successful":12}' | python scripts/metrics.py outcomes`
- `echo '{"attempts":100,"successes":80,"costs":{"model":40,"human":20},"revenue":120}' | python scripts/metrics.py unit-economics`
- `echo '{"baseline":0.20,"current":0.15,"rate":true}' | python scripts/metrics.py metric-change`

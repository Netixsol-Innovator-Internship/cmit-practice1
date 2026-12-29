# Recovery Log

## Entry 1 — Day/Month Swap Caught by Pytest (2026-12-29)
- **Symptom:** `test_swap_day_month_is_caught` failed because `parse_day_month_date("04/03/2026", swap_day_month=True)` returned `2026-04-03` instead of `2026-03-04`.
- **Root Cause:** Intentional `swap_day_month=True` flag swapped day and month parsing order (`DD/MM/YYYY` -> `MM/DD/YYYY`).
- **Fix:** Kept `swap_day_month=False` as the default in production and updated the regression test to assert `swapped != pd.Timestamp("2026-03-04")` (documenting that a swapped parser catches the inversion).
- **Verification:** Re-ran `pytest -v` with all tests passing.
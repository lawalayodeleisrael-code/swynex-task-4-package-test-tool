# SWYNEX Task 4 - Package and Test Tool

## How to run
python invoice_tool.py --input practice-data.csv --output output.csv
python -m unittest test_invoice_tool.py -v

## Validation Cases
| Case | Expected | Observed | Evidence |
|---|---|---|---|
| Empty records | 2 skipped | 2 skipped | Terminal output: Empty skipped: 2 |
| Duplicate records | 1 duplicate INV-002 skipped | 1 skipped | Terminal output: Duplicates skipped: 1 |
| Valid records | 4 kept in output.csv | 4 kept | output.csv contains INV-001,002,005,006 |

## Assumptions
Synthetic data only. Empty = missing invoice_id/customer/amount. Duplicate = same invoice_id twice.
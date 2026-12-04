# Program 1 — E-commerce data classification and storage analysis

**Aim:** Classify CSV customer records as structured, JSON transactions as semi-structured, and free-form reviews as unstructured. Compare file sizes and parsing effort.

## Inputs
- `input/customer_details.csv`
- `input/transaction_records.json`
- `input/product_reviews.txt`

## Run
```bash
python data_classification.py
```
Python 3.12+ recommended; standard library only.

## Pseudocode
1. Define the three input file paths and their data categories.
2. Read each file's byte size.
3. Parse CSV rows and print column names and row count.
4. Parse JSON documents and print record count.
5. Read text lines and print review count.
6. Compare schema and analytical effort.

## Expected result
The script prints the file sizes (which depend on the exact input files), CSV columns/rows, JSON record count and text review-line count. CSV is easiest for direct tabular analysis; JSON supports nested attributes; text needs tokenization/NLP for structured analysis.

## Execution status
Reference script and small sample inputs supplied. Re-run locally and retain your own output log.

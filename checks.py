import pandas as pd

EXPECTED_SCHEMA = {
    "order_id": "int64",
    "customer_id": "int64",
    "amount": "float64",
    "status": "object",
    "created_at": "object"
}

def check_nulls(df):
    null_counts = df.isnull().sum()
    null_pct = (null_counts / len(df) * 100).round(2)
    issues = null_pct[null_pct > 0].to_dict()
    return {
        "check": "null_check",
        "passed": len(issues) == 0,
        "details": issues or "No nulls found"
    }

def check_duplicates(df):
    dupe_count = df.duplicated().sum()
    return {
        "check": "duplicate_check",
        "passed": dupe_count == 0,
        "details": f"{dupe_count} duplicate rows found"
    }

def check_schema(df):
    mismatches = {}
    for col, expected_type in EXPECTED_SCHEMA.items():
        if col not in df.columns:
            mismatches[col] = "MISSING COLUMN"
        elif str(df[col].dtype) != expected_type:
            mismatches[col] = f"expected {expected_type}, got {df[col].dtype}"
    return {
        "check": "schema_check",
        "passed": len(mismatches) == 0,
        "details": mismatches or "Schema matches expected"
    }

def check_row_count(df, min_rows=100):
    row_count = len(df)
    return {
        "check": "row_count_check",
        "passed": row_count >= min_rows,
        "details": f"{row_count} rows (minimum expected: {min_rows})"
    }

def run_all_checks(df):
    return [
        check_nulls(df),
        check_duplicates(df),
        check_schema(df),
        check_row_count(df)
    ]
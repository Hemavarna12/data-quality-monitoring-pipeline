import pandas as pd
import sys
from checks import run_all_checks
from logger import init_db, log_results, generate_report

def load_data(filepath):
    try:
        df = pd.read_csv(filepath)
        print(f"Loaded {len(df)} rows from {filepath}")
        return df
    except Exception as e:
        print(f"ERROR: Could not load file — {e}")
        sys.exit(1)

if __name__ == "__main__":
    filepath = sys.argv[1] if len(sys.argv) > 1 else "sample_data.csv"

    init_db()
    df = load_data(filepath)
    results = run_all_checks(df)
    run_at = log_results(results)
    generate_report(results, run_at)

    # Exit with error code if any check failed (important for CI/CD)
    failed = [r for r in results if not r["passed"]]
    if failed:
        sys.exit(1)
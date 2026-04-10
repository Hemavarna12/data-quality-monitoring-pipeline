import sqlite3
import json
import datetime

DB_PATH = "dq_results.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS dq_results (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            run_at    TEXT,
            check_name TEXT,
            passed    INTEGER,
            details   TEXT
        )
    """)
    conn.commit()
    conn.close()

def log_results(results):
    conn = sqlite3.connect(DB_PATH)
    run_at = datetime.datetime.utcnow().isoformat()
    for r in results:
        conn.execute(
            "INSERT INTO dq_results (run_at, check_name, passed, details) VALUES (?,?,?,?)",
            (run_at, r["check"], int(r["passed"]), json.dumps(r["details"]))
        )
    conn.commit()
    conn.close()
    return run_at

def generate_report(results, run_at):
    passed = sum(1 for r in results if r["passed"])
    total = len(results)
    status = "✅ PASSED" if passed == total else "❌ FAILED"

    report = f"""
DATA QUALITY REPORT
===================
Run time : {run_at}
Result   : {status} ({passed}/{total} checks passed)

"""
    for r in results:
        icon = "✅" if r["passed"] else "❌"
        report += f"{icon}  {r['check']}\n"
        report += f"    {r['details']}\n\n"

    print(report)

    with open("dq_report.txt", "w") as f:
        f.write(report)

    print("Report saved to dq_report.txt")
    print("Results logged to dq_results.db")
"""Independent checks for the three learner files. Each check starts fresh."""
from http.client import HTTPConnection
import json
import os
import shutil
import sqlite3
import subprocess

from service import HOST, LAB, START, practice_server, sample


def request(port, path):
    conn = HTTPConnection(HOST, port, timeout=3)
    try:
        conn.request("GET", path)
        response = conn.getresponse()
        return response.status, json.loads(response.read())
    finally:
        conn.close()


def selftest():
    """Check the starter service separately from the intentionally faulty solutions."""
    with practice_server() as (port, idle):
        try:
            request(idle, "/orders/58")
        except ConnectionRefusedError:
            pass
        else:
            raise RuntimeError("The reserved test port should refuse a connection")
        if request(port, "/health") != (200, {"status": "ok"}):
            raise RuntimeError("Health endpoint failed")
        if request(port, "/orders/999")[0] != 404:
            raise RuntimeError("Missing order did not return 404")
        status, data = request(port, "/orders/58")
        if status != 200 or data.get("order") != 58 or type(data.get("stock")) != int:
            raise RuntimeError("Order endpoint or stock return type is broken")
    print("Service OK: connection refused, health 200, missing order 404, order 58 JSON.")
    print("Use 'python3 lab check' to test the learner files.")


def probe_cases():
    if not shutil.which("bash") or not shutil.which("curl"):
        raise RuntimeError("Run this part on Ubuntu with Bash and curl installed.")
    with practice_server() as (live, idle):
        for title, port, path, expected in [
            ("working endpoint", live, "/health", True),
            ("missing order", live, "/orders/999", False),
            ("closed port", idle, "/health", False),
        ]:
            url = f"http://{HOST}:{port}{path}"
            proc = subprocess.run(["bash", str(LAB / "probe.sh"), url],
                                  capture_output=True, timeout=5,
                                  env=dict(os.environ, NO_PROXY=HOST, no_proxy=HOST))
            yield title, expected, proc.returncode == 0


def query(start, scans):
    db = sqlite3.connect(":memory:")
    try:
        db.execute("""CREATE TABLE raw_scans
                   (order_id INTEGER, movement_id TEXT, quantity INTEGER)""")
        db.executemany("INSERT INTO raw_scans VALUES (58, ?, ?)", scans)
        db.execute("INSERT INTO raw_scans VALUES (99, 'A1', 17)")
        db.execute("PRAGMA query_only=ON")
        sql = (LAB / "stock.sql").read_text(encoding="utf-8")
        rows = db.execute(sql, {"start": start, "order_id": 58}).fetchmany(2)
        if len(rows) != 1 or len(rows[0]) != 1:
            raise ValueError("Return exactly one row with a single stock value")
        return rows[0][0]
    finally:
        db.close()


def cases(part):
    if part == "bash":
        yield from probe_cases()
        return
    if part == "python":
        from stock import remaining_stock as calculate
    else:
        calculate = query
    for name, start, scans, expected in [
        ("order 58", START, sample(), 20),
        ("two equal picks", 12, [("B1", 3), ("B2", 3)], 6),
        ("one retry", 9, [("C1", 2), ("C1", 2)], 7),
        ("empty order", 7, [], 7),
        ("late retry", 18, [("D1", 5), ("D2", 2), ("D1", 5)], 11),
    ]:
        yield name, expected, calculate(start, scans)


def check(part):
    files = {"bash": "probe.sh", "python": "stock.py", "sql": "stock.sql"}
    failed = False
    total_passed = total_run = 0
    for name in ([part] if part else files):
        print(f"\n{name.upper()}  lab/{files[name]}")
        passed = total = 0
        try:
            for title, want, got in cases(name):
                ok = type(got) is type(want) and got == want
                passed += int(ok)
                total += 1
                print(f"  OK    {title}" if ok else
                      f"  RETRY {title} | expected {want}, got {got}")
            print(f"  {passed}/{total} passed")
            total_run += total
            total_passed += passed
            failed |= passed != total
        except Exception as exc:
            failed = True
            print(f"  Cannot run this part: {exc}")
    if not part:
        print(f"\n{total_passed}/{total_run} checks passed across completed suites.")
    if failed:
        print("\nThe starter files contain deliberate faults. Work on one file at a time.")
    else:
        print("Now test one new case of your own.")
    return int(failed)

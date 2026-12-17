"""Run from the repository root with python3 lab."""
import argparse
import os
from datetime import datetime, timezone

from checks import check, request, selftest
from service import HOST, LAB, START, practice_server, sample


def record(lines):
    # Only the demo's own loopback events are saved. Never collect host settings.
    folder = LAB / ".local"
    try:
        folder.mkdir(exist_ok=True, mode=0o700)
        with (folder / "incident.log").open("a", encoding="utf-8") as log:
            log.write(datetime.now(timezone.utc).isoformat(timespec="seconds") + "\n")
            for line in lines:
                log.write(line + "\n")
        print("Local evidence: lab/.local/incident.log (ignored by Git).")
    except OSError as exc:
        print(f"Could not save local evidence: {exc}")


def first_run():
    with practice_server() as (port, idle):
        path = "/orders/58"
        print("ORDER 58   /   Find the listener")
        print(f"The scanner tried http://{HOST}:{idle}{path}")
        try:
            request(idle, path)
        except ConnectionRefusedError:
            first = f"ERROR port={idle} connection refused"
            print(first)
        else:
            raise RuntimeError("Expected the reserved test port to be closed")
        print("In a second terminal on the same Linux machine, run")
        print(f"  ss -ltnp | grep 'pid={os.getpid()},'")
        print("One terminal? Enter ? to inspect the listener here. Enter q to quit.")
        while True:
            guess = input("Which port is listening? ").strip().lower()
            if guess == "q":
                return
            if guess == "?":
                print(f"LISTEN  {HOST}:{port}  process={os.getpid()}")
            elif guess == str(port):
                break
            else:
                print("Look after the colon in the local LISTEN address. Try ? for help.")
        # Connect only to our listener. Never use user input as a destination.
        code, result = request(port, path)
        last = f"INFO port={port} HTTP={code} order=58 stock={result['stock']}"
        print(last)
        print(f"Start: {START} units. Each distinct movement counts once per order.")
        print("Scans:", "  ".join(f"{key}={qty}" for key, qty in sample()))
        record([first, last])
    print("The practice listener has stopped. No system service was changed.")
    print("Next: calculate the balance yourself. Should the scanner trust HTTP 200?")
    print("Compare with the rules using 'python3 lab check python'.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", nargs="?", default="start",
                        choices=["start", "serve", "check", "selftest"])
    parser.add_argument("part", nargs="?", choices=["bash", "python", "sql"])
    args = parser.parse_args()
    if args.part and args.action != "check":
        parser.error("Use a part only with check.")
    if args.action == "check":
        return check(args.part)
    if args.action == "selftest":
        selftest()
    elif args.action == "serve":
        with practice_server() as (port, _):
            print(f"Local only: http://{HOST}:{port}", flush=True)
            print("GET /health   /orders/58   /orders/999")
            input("Press Enter to stop. ")
    else:
        first_run()


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (KeyboardInterrupt, EOFError):
        print("\nLab stopped.")

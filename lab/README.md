# Order 58

A scanner cannot reach an order service. When the connection works, the stock can still be wrong.

## First run

From the repository root on Ubuntu, use Python 3.9 or newer. The first exercise needs only the Python standard library. Run as a normal user.

```bash
python3 lab
```

1. The program opens a temporary listener on `127.0.0.1` and tries a different, closed port. Predict what a working connection would prove.
2. Keep the program running. Use the printed `ss` command in a second terminal **on the same machine**, or type `?` in the first terminal. Read the number after the last colon in the local address.
3. Enter that port. The client requests order 58 and the temporary listener stops. Type `q` to leave early.
4. Calculate the stock from [the four scans](scans.csv). The shelf started with 30 units. Two messages with the same movement ID in one order represent a single pick. Different movements can have equal quantities.

**First result** — Explain the connection failure and the incorrect balance separately. The run appends local evidence to `lab/.local/incident.log`. A new run uses fresh ports. Keep the log private.

If you only have Windows, try `py -3 lab` and type `?`. Use Ubuntu for Linux commands and Bash.

## Linux and networking

The service is local to the computer running the exercise. A Windows client cannot use its own loopback address to reach a service on Ubuntu.

```bash
ip -br -4 addr
ip -4 route show default
ip -4 route get 127.0.0.1
grep 'ERROR' lab/.local/incident.log
tail -n 3 lab/.local/incident.log
```

Compare the local route with the route to your Windows client using its private address. Identify the selected interface and decide whether the router is involved. Keep addresses, hostnames and screenshots off GitHub.

To keep the practice service up, run `python3 lab serve`. Use the printed URL in a second terminal on the same machine. Compare `/health`, `/orders/58` and `/orders/999` with `curl -i`. Press Enter in the first terminal to stop it. Repeat the request and compare the error with an HTTP 404. Leave the existing website and firewall alone.

## First commit

Work on your own practice branch. Write a short `lab/incident-01.md` in your own words. Include your prediction, one sanitized observation, an explanation of the two faults and one check you would add. Identify any help you needed. Only report what you actually ran.

```bash
git status --short
git add -- lab/incident-01.md
git diff --cached
git commit -m "Trace a local connection failure and check order 58"
```

Review the staged content before committing. Keep raw captures and scratch files under `lab/.local/`.

## Three small fixes

Run `python3 lab selftest` to check the practice service. It can pass while the exercises still have bugs. Then use **one row at a time**. The first run of each exercise below should fail some checks and return exit code 1.

| Change this file | Run from the repository root | Finish when |
| --- | --- | --- |
| [probe.sh](probe.sh) | `python3 lab check bash` | On Ubuntu with Bash and curl, only a healthy endpoint exits 0. A missing order and a closed port fail quickly. |
| [stock.py](stock.py) | `python3 lab check python` | One movement counts once per order. A later retry is ignored, equal picks with different IDs still count and an empty order keeps its starting balance. |
| [stock.sql](stock.sql) | `python3 lab check sql` | A single read-only query on `raw_scans(order_id, movement_id, quantity)` gives the same answer using `:start` and `:order_id`. Ignore the other order in the fixture. |

Run `python3 lab check` to see the combined result. All 13 checks can pass without editing the [checks](checks.py), [server](service.py) or sample data. Add a new case of your own when a fix works. The current inputs model exact retries. Handling conflicting quantities is a separate application task.

## Build the application

| Next change | Evidence to keep |
| --- | --- |
| **API and database** | Add a write endpoint with a unique order and movement pair. Reject conflicting data. Prove a duplicate cannot deduct twice and a restart keeps the balance. |
| **Linux deployment** | Run the application as a dedicated user in a separate lab environment. Verify the service directly, then through a test reverse proxy. Keep the original static site intact. |
| **Containers and delivery** | Start a clean local copy, persist its data and make a failed stock test block a release. |
| **Monitoring and recovery** | Reproduce an HTTP failure and a wrong HTTP 200 response. Document which signal found each one. Restore a backup into a separate database. |
| **Cloud and automation** | Rehearse a deployment and rollback in an isolated environment. Use a funded cloud sandbox only if available. Clearly label local simulations. |
| **AI and handover** | Compare suggestions against known fictional incidents and the deterministic checks. Explain a recovery without an assistant, first in French and then in English. |

These are future builds. Each one needs its own results before it belongs in the [project overview](../README.md).

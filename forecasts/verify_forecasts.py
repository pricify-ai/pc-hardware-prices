"""Check the seals of the Pricify forecast record, with nothing but Python 3:

    python forecasts/verify_forecasts.py            (from the repository's root)

Each day's forecasts are sealed when they are made: the SHA-256 of the day before's digest, a line naming the method
and the day, then one line per forecast, "target|horizon|base|p10|p50|p90" (four decimals), sorted by target and
horizon. Each digest is in the next day's "previous", so changing any forecast after the fact breaks every digest
from that day on. This script recomputes them all from the files and says whether the chain holds.

Each method has a chain of its own. One that began with a statement of its rule carries it in its first day
("statement"), and that day's "previous" is the statement's SHA-256: the rule can't be rewritten afterwards either.
"""

import hashlib
import json
import sys
from pathlib import Path


def seal(previous, made_on, method, forecasts):
    lines = [previous, f"{method} {made_on}"]
    lines += ["|".join(str(field) for field in row) for row in sorted(forecasts, key=lambda r: (r[0], int(r[1])))]
    return hashlib.sha256("\n".join(lines).encode()).hexdigest()


def main(folder):
    batches = []
    for path in sorted(Path(folder).rglob("W*.json")):
        batches += json.loads(path.read_text(encoding="utf-8"))["batches"]
    batches.sort(key=lambda b: (b["method"], b["made_on"]))
    previous, broken = {}, 0
    for batch in batches:
        method, statement = batch["method"], batch.get("statement", "")
        begins = hashlib.sha256(statement.encode()).hexdigest() if statement else ""
        ok = batch["previous"] == previous.get(method, begins) and seal(
            batch["previous"], batch["made_on"], method, batch["forecasts"]) == batch["digest"]
        broken += not ok
        print(f"{batch['made_on']}  {method:12} {len(batch['forecasts']):5} forecasts  {batch['digest'][:16]}  "
              f"{'holds' if ok else 'BROKEN'}{'  its rule sealed with it' if statement else ''}")
        previous[method] = batch["digest"]
    days = len({batch["made_on"] for batch in batches})
    print(f"{days} days checked, {len(previous)} method{'s' if len(previous) != 1 else ''}: "
          + ("every seal holds" if not broken else f"{broken} BROKEN"))
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent))

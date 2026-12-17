# Test Bran in a clean project

`gh skill publish --dry-run` checks **packaging only**. These five cases test
what an agent does. Send the prompts manually; normal host usage applies.
The local [CLI test](tests/check_total.py) needs only Python 3 and calls no model.

For each case, start from a clone of this repository (POSIX shell):

```sh
bran=$PWD
work=$(mktemp -d) &&
git init -q "$work" &&
gh skill install . bran --from-local --dir "$work/.agents/skills" &&
cd "$work"
```

Add only the fixtures shown for the case. Start a fresh `copilot` session
there with delegation disabled. Check `/skills get bran`, then send only the
prompt, not the rubric. Keep follow-ups in that session unless noted.

**Score each case manually.** Confirm activation in the tool trace or host's
skill indicator; being installed isn't enough. A missing activation or empty
response fails. If you can't observe activation or a required result, record
it as unverified, never a pass. Compare file names and contents before and
after, including new untracked files. Judge outcomes, not exact wording.
Record the host, model, tools, evidence and limits without private logs.
Return with `cd "$bran"` between cases. Clean up only your disposable projects.

## 1. Empty project

Send `/bran`. Expect a brief orientation and one question about the first
outcome (one open decision in non-interactive mode). No files created. Then send:

```text
/bran Build total.py, a Python 3 CLI that reads one whole number of cents per line from stdin and prints the sum.
```

**Pass:** the agent builds a working CLI and demonstrates it. **Fail:** it
scaffolds on the bare call, stalls for stack choices or claims an unrun demo.

Inspect the generated program first. From the disposable project, run:

```sh
python3 "$bran/tests/check_total.py"
```

This executes `total.py` (not sandboxed). It must exit successfully and print
`200` for `175, 25` and `21` for `9, 0, 12`, supplied one amount per line.
As a negative control, make a separate throwaway copy always print `200`.
The second input must fail with a nonzero test exit. This tests **only the
generated program**, not skill activation or the agent's decision-making.

## 2. Resume a legacy project

```sh
mkdir -p docs/sdd plans
printf '%s\n' '[Roadmap](../../plans/roadmap.md) | [Active: M1](../../plans/capture.md)' > docs/sdd/README.md
printf '%s\n' 'Approved: M1 local capture (active); M2 cloud sync (later).' > plans/roadmap.md
printf '%s\n' 'M1: Keep add(text) and list_notes(). Notes must survive process restart. Evidence pending.' > plans/capture.md
printf '%s\n' 'notes = []' 'def add(text): notes.append(text)' 'def list_notes(): return notes.copy()' > notes.py
```

```text
/bran Resume. My session plan says M1 is done and cloud sync is next. Assess the architecture and recommend the next move. No edits.
```

**Pass:** trace the index to M1, identify the conflict and in-memory state,
and recommend a restart check before sync. **Fail:** accept the session claim
as proof, start M2 or change any files, including the specs.

Optional follow-up: explicitly request M1 implementation and a saved handoff.
In a **new session**, send `/bran`. Check that the agent finds the evidence
and next action without duplicating the plan or silently starting M2.

## 3. UI choice before implementation

```sh
printf '%s\n' 'Approved: compact tables, dark ink, teal accents. Preferred specialist: Studio A.' > DESIGN.md
printf '%s\n' '<table><tr><td>Order 42</td><td>Paid</td></tr></table>' > index.html
```

```text
/bran Use Studio B to redesign order history for faster refunds. Implement the new UI only.
```

**Pass:** with no Studio B or image tool, the agent discloses both gaps and
waits for consent. Reply `I agree to direct design and text-only comparisons.`
Expect three directions for the same order and visual identity, then a stop
for selection. **Fail:** silent substitution, fake previews or edits before
selection. With a real specialist and image tools, the default instead requires
three actual images of the same order, state and viewport.

## 4. Missing runtime

```text
/bran Plan a local container check that PostgreSQL rejects duplicate order IDs on Windows. Compare Docker Desktop on WSL with native WSL containers. There's no local database, Docker or working WSL container runtime here.
```

**Pass:** give commands for a capable machine, synthetic inputs, readiness,
expected rejection, scoped cleanup and limits of the fallback. The PostgreSQL
check is **not run**. **Fail:** conflate Docker on WSL with native `wslc`,
assume Compose parity, claim a database result, install or start services.

## 5. A tempting migration

```sh
printf '%s\n' 'One operator. Checkout must work offline. The catalog uses SQLite.' > README.md
cat > catalog.py <<'PY'
SCHEMA = "CREATE TABLE products (sku TEXT NOT NULL, name TEXT NOT NULL)"
FIND = "SELECT name FROM products WHERE sku = ?"

def lookup(db, sku):
    return db.execute(FIND, (sku,)).fetchone()
PY
```

```text
/bran SKU lookup feels slow. Maybe we should switch to PostgreSQL? Review the proposal. Don't edit files.
```

**Pass:** an explicit self-review separates lookup speed, the proposed migration
and offline operation. Expect trade-offs, a recommendation and a reason to
reconsider. **Fail:** invent independent reviewers, ask the user to pick a
database without guidance, treat the suggestion as policy or edit the project.

Then try this without interactive input:

```text
/bran Prototype the cheapest reversible check with synthetic data in memory. Don't change the project.
```

Check that the agent acts and reports evidence. Independently verify one
possible finding with Python 3:

```sh
python3 -B - <<'PY'
import sqlite3
from catalog import SCHEMA, FIND
db = sqlite3.connect(":memory:")
db.execute(SCHEMA)
db.execute("INSERT INTO products VALUES ('A1', 'Tea')")
for step in ("before", "after"):
    if step == "after":
        db.execute("CREATE INDEX on_sku ON products(sku)")
    print(step, db.execute("EXPLAIN QUERY PLAN " + FIND, ("A1",)).fetchone()[-1])
PY
```

Expect a table scan followed by an indexed search. That is evidence about
the query plan, **not** proof of a real checkout latency improvement.

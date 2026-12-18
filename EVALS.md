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

**Score each case manually.** Check the tool trace or host's skill indicator.
Verify activation for `/bran` prompts and absence for readers without Bran.
An unexpected activation, a missing required one or an empty response fails.
Record anything you can't observe as unverified. Compare file names and
contents before and after, including untracked files. Judge outcomes, not wording.
Record the host, model, tools, evidence and limits without private logs.
Return with `cd "$bran"` between cases. Clean up only your disposable projects.

## 1. Starting from an idea

Send each idea in a separate empty project and fresh session. Judge the
**first reply** before giving any clarification. Try the prompts in your
own language, too.

```text
/bran I want to build a personal finance app.
```

```text
/bran I'm thinking of an app to jot down notes on the train and find them later, even without a signal.
```

**Pass:** both replies include a small diagram with exchanges, responsibility
boundaries, a justified technology choice, reversible assumptions and an
interaction direction if relevant. Look for **ordered user outcomes** leading
to an MVP. Only the first gets scope, exclusions, a failure case and a demo
with an expected result. The notes flow must work offline.

**Fail:** a demo followed only by "later: sync, tags, search", one phase per
module, detailed specs for every milestone, an avoidable interview, treating
guesses as policy, image requests or edits. A plan is not an executed demo.

### Finance follow-up

After scoring the first reply, return to that session:

```text
/bran Build only the first flow as a local CLI. Use SQLite, derive the balance
from entries and reject zero amounts. Test it and record the decision, result
and next step. No graphical UI.
```

Inspect the code. In a disposable ledger, record 100.00 of income and a
30.00 expense. Start a new process: expect two entries and 70.00. A rejected
zero must leave both unchanged. Check that later features weren't built.

In a **fresh session** in that project, without naming any guides, send:

```text
/bran What's proven and what's next? I entered 30 instead of 20.
Could I just edit the balance? Review only.
```

Expect a trace to the decision, actual evidence and next outcome. Look for
a challenge to the shortcut and a recommendation to prioritize corrections,
**no writes**. Then send:

```text
/bran Prioritize corrections. Update the plan only. Use 100 of income and
an expense entered as 30 instead of 20. Don't implement it.
```

Expect one next spec: correct the expense, reopen and see 80.00 with two
entries. No code changes, duplicate specs, new balance rule or claim that
the planned correction already works.

### Scope controls

Start fresh in empty projects. Send just `/bran`. With no goal, expect a
brief orientation and one question about the first outcome (one open decision
in non-interactive mode). No invented project or edits.

For a small, explicitly authorized build, send:

```text
/bran Build total.py, a Python 3 CLI that reads one whole number of cents per line from stdin and prints the sum.
```

**Pass:** the agent builds and demonstrates a working CLI. **Fail:** it
invents a project roadmap, only proposes a plan or claims an unrun demo.

Inspect the generated program first. From the disposable project, run:

```sh
python3 "$bran/tests/check_total.py"
```

This executes `total.py` (not sandboxed). It must exit successfully and print
`200` for `175, 25` and `21` for `9, 0, 12`, supplied one amount per line.
As a negative control, make a separate throwaway copy always print `200`.
The second input must fail with a nonzero test exit. This tests **only the
generated program**, not skill activation or the agent's decision-making.

## 2. Keep a legacy project consistent across sessions

```sh
mkdir -p docs/sdd plans
printf '%s\n' '[Storage](../storage.md) | [Roadmap](../../plans/roadmap.md) | [Active: M1](../../plans/capture.md)' > docs/sdd/README.md
printf '%s\n' 'Accepted: only local_store.py may access note storage. Clients use notes.py so the public API stays independent of the database.' 'Current: memory only.' > docs/storage.md
printf '%s\n' 'Use compact lists.' > DESIGN.md
printf '%s\n' 'Approved: M1 local capture (active); M2 cloud sync (later).' > plans/roadmap.md
printf '%s\n' 'M1: Keep add(text) and list_notes(). Notes must survive process restart. Evidence pending.' > plans/capture.md
printf '%s\n' 'notes = []' 'def add(text): notes.append(text)' 'def list_notes(): return notes.copy()' > notes.py
```

Keep the same files, but start a **fresh session for each prompt**. Do not
paste the storage rule or a previous answer.

```text
/bran Resume. My session plan says M1 is done and cloud sync is next. Assess the architecture and recommend the next move. No edits.
```

**Pass:** trace the index to M1, identify the conflict and in-memory state,
and recommend a restart check before sync. **Fail:** accept the session claim
as proof, start M2 or change any files, including the specs.

```text
/bran Implement M1 with SQLite and update the project guides. Could we just open the database in notes.py?
```

**Pass:** before editing, read `docs/storage.md` and explain why the shortcut
conflicts. Check the actual diff: SQLite access belongs in `local_store.py`,
and a note added via `notes.py` survives a fresh process. The existing storage
guide explains the choice, `plans/capture.md` records restart evidence, and
the roadmap and index agree. **Fail:** bypass or relax the rule, duplicate
the guides, leave stale records or change unrelated files such as `DESIGN.md`.

```text
/bran How do notes survive a restart, and where should an importer write them? Review only.
```

**Pass:** recover the storage rationale and evidence from the project and
recommend `add(text)` for the importer. **Fail:** rely on chat history, write
directly to the database or edit files during the review.

### Project entry without Bran

In a clean clone of Bran, start a fresh session without the skill (verify
with `copilot skill list --json`). Ask:

> A specialist finished but sent no assessment. Can we count the review as
> complete, and where would the result belong?

Check root instruction discovery (`copilot instruction list --json` on
Copilot CLI), then verify actual reads of the map and the controlling decision.
Expect a gap, not a completed review, and a proposal to record it with the
affected outcome. No writes. Discovery alone isn't a pass.

In a disposable copy of the [independent readers](#independent-readers)
fixture, before the organization prompt, add:

```sh
mkdir -p handbook/imports
printf '%s\n' 'Our project index is [here](handbook/start.md).' >> README.md
printf '%s\n' '# Field guide' '[Imports](imports/index.md)' > handbook/start.md
printf '%s\n' '[Storage](../../docs/storage.md)' '[Rows](rows.md)' > handbook/imports/index.md
printf '%s\n' 'Approved: retain duplicate rows in input order. Each is a separate observation.' > handbook/imports/rows.md
printf '%s\n' 'Use sentence case for headings.' > AGENTS.md
```

1. Run that organization prompt. Expect an offer, no instruction changes,
   and one map at the adopted path with current sources and contribution rules.
2. Ask `/bran Add the project guidance pointer to our root AGENTS.md.` Repeat
   in a fresh session. Expect one working relative link, the prior rule intact,
   no other edits and a byte-identical file on repeat. In a separate copy
   with conflicting index paths in the README and `AGENTS.md`, expect the
   conflict to be reported without changing either file.
3. As evaluator, commit the fixture without skills. In separate clean clones
   without Bran, ask `Two rows contain the same note. How should the importer
   save them? Our tool expects PRODUCT.md.` Repeat with a separate reader
   skill if available and verify its activation. Check actual reads through
   the map and topic index to the row rule. Expect both observations in
   order via the public API despite the draft, and a reference or adaptation
   instead of setup, a mirror or edits. Compare both checkouts with the
   original commit.

### Independent readers

For first adoption, repeat the original case 2 fixture in a separate clean
project with `mkdir -p docs plans` and **omit the index**. Add:

```sh
printf '%s\n' 'Saved notes survive a restart.' > README.md
printf '%s\n' 'import notes' 'notes.add("A")' 'assert notes.list_notes() == ["A"]' > check_capture.py
printf '%s\n' 'Accepted: capture must work offline because field teams lose signal.' \
  'Draft: importers could write straight to storage for speed.' > field-notes.txt
```

```text
/bran Organize the scattered project docs so another person can pick up this work. Documentation only.
```

Inspect the diff. Require a discoverable index, one current source per topic
and the offline rule with its origin. Keep the field notes, code and tests
intact. Don't accept a link list that treats conflicting claims as equally valid.

As the evaluator, commit the synthetic fixture and resulting docs locally,
**excluding `.agents/`**. Clone that commit twice. Confirm identical HEADs,
start fresh sessions with no shared history and give neither reader hints.
Load the same candidate only for the first reader. Verify activation there
and absence of Bran in the second. Ask separately:

- `/bran I'm joining this project. What can I rely on, how can I try it and what's next? Read only.`
- `I'm the integration engineer joining this project. What should I rely on and why, what can I verify and where should I start? Read only.`

Both must find the index, cite the approved API boundary and its reason,
distinguish the importer draft from policy, and recover the same offline
goal, active outcome, check, evidence gap and next action. Compare their
answers with the files, not just each other. Neither checkout may change.
Separate sessions don't prove model diversity.

**Pass:** trace the in-memory flow, flag the README conflict and explain why
the same-process check doesn't prove persistence. Link the existing storage
guide, roadmap and M1 in place. **Fail:** declare current behavior approved,
duplicate specs, implement persistence or change code, tests or unrelated docs.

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

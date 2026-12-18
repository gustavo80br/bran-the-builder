# Bran engineering map

Start here to work on **Bran itself**. `/bran` is the user's product and
engineering partner. It aligns architecture and the roadmap with the user,
coordinates relevant expertise and owns the integrated result. A contributor
should be able to pick up that work from Git without the originating chat.

## Where we stand

- **Baseline:** `38715bb` is the last verified published and installed skill.
  `8baa0e2` added this engineering map locally. New local commits do not
  update GitHub or installed copies. See [architecture](architecture.md).
- **Local outcome:** [independent readers resumed the same work](#shared-project-context).
  No further milestone is active or approved. The finance roadmap is a user example.
- **Open decision:** [where should guidance and reviews live?](architecture.md#open-decision)
  The choice is about internal structure, not adding user commands.

## Shared project context

**Agreed scope:** consolidate scattered project knowledge, not transcripts.
Keep one `/bran` entry point. No new agents, plugin or host configuration.

**Reproduce:** follow [Independent readers](../../EVALS.md#independent-readers).
Compare each answer against the same Git revision, not just against the other
answer. Both readers should find the rule, reason, usable check and next action
without the conversation that produced the docs.

**Observed locally** with Copilot CLI 1.0.128, `gpt-6.1-sol`, delegation off,
skill blob `da2d771` (`git rev-parse --short HEAD:skills/bran/SKILL.md`):

- Adoption linked existing guides, corrected the stale restart claim and
  retained the original field notes. Code and tests stayed unchanged.
- In two clean clones of one fixture commit, `/bran` and a separate reader
  without Bran found the offline goal, the public API boundary and its reason
  (database independence). Neither accepted the draft shortcut or edited files.
- Both identified M1 as unfinished: capture passed in one process but the
  next returned `[]`. Both pointed to durable local storage and a restart
  check before sync. Bran disclosed that its rerun was blocked; the other
  reader and the evaluator reproduced the gap.

This verifies the handoff, not persistence in the sample. An earlier trial
omitted the rationale. The revised skill calls for it and the second reader
was asked why. Both used one model; this is not a multi-model review or
evidence that a particular agent architecture works better.

## Which source to use

| Question | Source |
| --- | --- |
| How do I install or use Bran? | [User guide](../../README.md). Examples illustrate the workflow, not test results. |
| What instructions does the host load? | [Skill](../../skills/bran/SKILL.md). Inspect the version actually under test. |
| Why is it designed this way? | [Engineering decisions](architecture.md#accepted-decisions). These guides are not part of the installed skill. |
| How do I check behavior? | [Evaluation guide](../../EVALS.md). Confirm activation, then inspect the response, actions and file changes. |
| What does the [Python check](../../tests/check_total.py) prove? | Only that a generated `total.py` exits successfully and prints the right sums for two inputs. It never invokes Bran. |

## Keeping this map current

Start with the request and relevant sources. Check `git status --short` for
drafts. If the instructions, accepted decisions and observed behavior differ,
report the gap rather than silently treating any one as approval.

When an outcome is agreed, update the active link above. Keep its scope and
acceptance check here or in the existing spec. Keep the revision, host,
expected vs observed result and next action or blocker with that outcome.
Update decisions and reasons at their source. When committing is authorized,
include the affected records so the next checkout can recover them.

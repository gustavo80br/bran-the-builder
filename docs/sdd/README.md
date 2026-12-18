# Bran engineering map

Start here to work on **Bran itself**. `/bran` is a portable skill for
evolutionary spec-driven development: guide the next design decision, verify
one useful outcome and keep that knowledge in the project across sessions.

## Where we stand

- **Baseline:** `38715bb` ships one Markdown skill. See [architecture](architecture.md)
  and [evidence and limits](architecture.md#evidence-and-limits).
- **Active milestone:** none. The milestones in the finance example belong
  to a fictional app, not to Bran. No sequence of work has been approved.
- **Open decision:** [where should guidance and reviews live?](architecture.md#open-decision)
  The choice is about internal structure, not adding user commands.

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

When an outcome is agreed, replace the active line above with its scope and
acceptance check or a link to the existing spec. Keep the revision, host,
expected vs observed result and next action or blocker with that outcome.
Update decisions and reasons at their source. When committing is authorized,
include the affected records so the next checkout can recover them.

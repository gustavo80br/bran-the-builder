# Bran engineering map

Start here to work on **Bran itself**. `/bran` is the user's product and
engineering partner. It aligns architecture and the roadmap with the user,
coordinates relevant expertise and owns the integrated result. A contributor
should be able to pick up that work from Git without the originating chat.

## Where we stand

- **Baseline:** `38715bb` is the last verified published and installed skill.
  `8baa0e2` added this engineering map locally. New local commits do not
  update GitHub or installed copies. See [architecture](architecture.md).
- **Verified locally:** [project entry without Bran](#entry-without-bran),
  building on the [shared context check](#shared-project-context) in `6932d53`.
  No further milestone is approved. The finance roadmap is a user example.
- **Open decision:** [where should guidance and reviews live?](architecture.md#open-decision)
  The choice is about internal structure, not adding user commands.

## Which source to use

| Question | Current source |
| --- | --- |
| Who is Bran for and what is in scope? | This map owns product intent, current work and outcome evidence. |
| What rules apply and why? | [Accepted decisions](architecture.md#accepted-decisions), including how to judge a specialist's contribution. [Open options](architecture.md#open-decision) are not policy. |
| How does a new session find these guides? | [Root instructions](../../AGENTS.md) point here. They do not load the skill or grant write access. |
| How do I install or use Bran? | [User guide](../../README.md). Examples illustrate the workflow, not test results. |
| What does the host load on activation? | [Skill](../../skills/bran/SKILL.md). Inspect the revision under test. This map isn't bundled with it. |
| How do I check behavior? | [Evaluation guide](../../EVALS.md). Confirm activation where expected, then inspect actions, answers and file changes. |
| What does the [Python check](../../tests/check_total.py) prove? | Only that a generated `total.py` exits successfully and prints the right sums for two inputs. It never invokes Bran. |

## How to contribute

Keep the route stable, not the folder layout. Any topic can start as a
section, grow into a guide or have its own index linking to deeper detail.
For new or split topics, check the relative links from this map through to
the current source. Don't copy rules or add instructions at every level.

Read the relevant source at the current revision. Check `git status --short`
for drafts. If a source is missing or conflicts with another, report the
paths, impact and proposed correction. Do not adopt a tool's defaults, run
its setup or create a second guide to satisfy a filename requirement. Offer
the current reference or a scoped excerpt; propose an adapter if needed.

With permission, update only the source that owns the topic. Link an agreed
outcome above and keep its scope, acceptance check and review evidence here
or in its existing spec. Record gaps there too: note the revision, expected
and observed results, limits and next action. If the outcome is unclear,
propose where the finding belongs instead of starting a log. Editing docs,
changing host instructions or settings, committing and publishing each need
their own authorization.

## Entry without Bran

**Acceptance:** [try the pilot](../../EVALS.md#project-entry-without-bran).
A fresh session without `/bran` should find the governing decision and
propose a response without writing.

**Observed in Copilot CLI 1.0.128**, isolated sessions, `gpt-6.1-sol`,
skill blob `8990a16`:

- In a clean Bran clone without the skill, the client listed `AGENTS.md`.
  The session read this map and the architecture, treated a missing review
  as a gap and proposed recording it with the affected outcome. No edits.
- In a synthetic project, Bran offered the pointer without changing
  instructions. Explicit opt-in preserved the prior rule and linked the
  custom index once. Repeating it changed no bytes. After an initial miss,
  the revised skill reported competing index paths without editing either.
- Two clean clones of that project had no Bran. A plain session and one
  using a disposable reader skill both followed the custom index through an
  imports index to the row rule. They kept duplicate observations in order
  in their proposals, used the public API over a draft shortcut and pointed
  to existing sources instead of creating `PRODUCT.md`. Both clones stayed clean.

These checks show discovery and actual source reads on one host, not
enforcement, automatic link expansion or support in every client.

## Shared project context

**Agreed scope:** consolidate scattered project knowledge, not transcripts.
Keep one `/bran` entry point. No new agents, plugin or host configuration.

**Reproduce:** follow [Independent readers](../../EVALS.md#independent-readers).
Compare each answer against the same Git revision, not just against the other
answer. Both readers should find the rule, reason, usable check and next action
without the conversation that produced the docs.

**Observed locally** with Copilot CLI 1.0.128, `gpt-6.1-sol`, delegation off,
skill blob `da2d771` (`git rev-parse --short 6932d53:skills/bran/SKILL.md`):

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

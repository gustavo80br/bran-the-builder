# Bran product roadmap

[Engineering map](README.md) | [Architecture](architecture.md) | [Evaluation guide](../../EVALS.md)

**Local MVP demonstrated in Copilot CLI.** These are outcomes for Bran,
not a release or a guarantee across hosts. No further milestone is approved.
To evaluate a change, [repeat the affected cases](../../EVALS.md) and compare
the installed skill tree, not just the repository commit.

| Outcome | What someone can try | Evidence or status |
| --- | --- | --- |
| M0. Shape an idea | Describe a product and get architecture, ordered outcomes and one concrete demo. | [Baseline trials](architecture.md#evidence-and-limits) |
| M1. Resume from Git | Pick up the same project without the original conversation. | [Independent readers](README.md#shared-project-context) |
| M2. Share the map | Follow a root pointer to a current rule without invoking Bran. | [Entry pilot](README.md#entry-without-bran) |
| M3. Set direction | Challenge a failing approach without prematurely committing to a roadmap. | [Checked](#direction-check) |
| M4. Get an integrated review | Hear a recommendation that reconciles actual specialist findings. | [Native reviews](#native-reviews) |
| M5. Choose a UI | Compare three real previews before product edits. | [Visual choice](#visual-choice) |
| M6. Use the delivery | Run a working flow, check its contracts and reproduce its evidence. | [Local delivery](#local-delivery) |
| M7. Complete the loop | Start with an idea and return to a verified, integrated app in fresh sessions. | [Fresh handoff](#fresh-handoff) |

## Direction check

In the [replanning exercise](../../EVALS.md#replanning-an-existing-project),
`32e7cb4` stopped in chat but annotated the existing plan. After the fix in
`249d0ac`, Copilot CLI compared keeping, stabilizing and replacing storage.
On replay at `5949d3e`, a factual correction in autopilot left direction
pending. Only explicit agreement and a request for milestones produced a
proposal, in chat. Plans and code stayed byte-identical. A separate explicit
reorder changed only the roadmap.

## Integrated trial

[One app across sessions](../../EVALS.md#one-app-across-sessions) used the
skill from clean commit `5949d3e` (`skills/bran` tree `bc379379a59ee5330d33b7304d2610d30052e526`).
The evaluator installed it with `gh skill install --from-local`, compared
the core and four guides with Git, and checked activation, guide reads and
file changes. Four fresh Copilot CLI 1.0.128 sessions used `gpt-6.1-sol`
on macOS, with follow-ups within each stage. The evaluator committed the
synthetic app locally between stages. No app code or session logs ship here.

An offline walking notebook idea got a phone-based proposal, ordered outcomes
and one detailed demo, without edits. The evaluator chose a laptop CLI instead.
Bran built only capture, listing and a loopback feed, recording why SQLite
access belonged in one module. No viewer shipped in that first increment.

### Native reviews

The second session questioned a proposed JSON copy on every save. Three
parallel native `rubber-duck` calls received the same clean revision and
read-only brief. All three returned source-based assessments. The start and
completion events showed **one reviewer model** (`claude-sonnet-5.5`), not
three different models.

Bran checked the handler and freshness test. It rejected the claim that any
cache necessarily becomes authoritative, but found no measured speed problem
to justify two independently failing writes. It recommended filtering the
existing feed. Review changed nothing. Only after explicit agreement did the
next plan and decisions change, without implementation. In a separate control,
"done" and missing inputs counted as **zero** assessments.

### Visual choice

The third session received a request to build the viewer, not a prompt for
options. With no Impeccable, it used local Playwright and Chromium to show
three 1280 × 850 PNGs of the same filtered note: inline, split and focused.
It stopped for selection without a format question. File names and hashes
including untracked files matched before and after.

The evaluator selected **B, split view**, for this fixture only. The running
screen kept the list beside the selected note at the same viewport. It added
Back, keyboard focus, actual UTC times and reload guidance. This was a visual
comparison, not pixel equality or real-user approval.

An independent redesign case kept the existing compact tables and teal
accents. No renderer, a mandatory unavailable specialist, and a missing
packaged UI guide each stopped their respective cases before product edits.

### Local delivery

Eight Python tests passed. An evaluator check reopened two CLI notes in
new processes, matched them to the feed, rejected blank input and HTTP
POST without mutations, then observed another CLI save on the running feed.
The backend and original Python test files stayed byte-identical through UI work.

The real browser filtered by trail, opened a note, went back, cleared the
filter and saw new CLI data on reload. Keyboard and 390px layouts worked.
Browser routing blocked external traffic. Malformed responses were injected;
the main flow used the running server and a disposable SQLite database.

An initial test passed by selecting an internal value, but two visible
options said "All trails". After evaluator feedback, Bran distinguished
the stored name from the unfiltered action and tested visible labels.
An independent rerun selected one note versus all five. The exported app
also passed its Python and browser checks after extraction.

### Fresh handoff

In a clean clone without the conversation, the fourth session followed the
map to the decisions, delivery record, implementation and tests. It recovered
both flows, the rejected shortcut, the evaluator's choice and the label fix.
It separated recorded passes from fresh execution and proposed trying the
current flow rather than inventing new work. The clone remained unchanged.

## Other checks and limits

- Adoption exposed two mistakes: annotating raw notes and creating a tool's
  preferred file. After `ac62127` and `5949d3e`, the notes stayed intact.
  A reader without Bran followed a custom two-level map instead of creating
  a mirror. Reapplying the pointer changed no bytes.
- With delegation disabled, Bran labeled the [migration review](../../EVALS.md#5-a-tempting-migration)
  a self-review. Only the authorized in-memory experiment ran. A non-unique
  index changed a scan to an indexed lookup, not proof of production latency.
- The [Windows container case](../../EVALS.md#4-missing-runtime) tested
  planning without a runtime at `249d0ac`, not execution on Docker or WSL.

Only the local host and Chromium were exercised. Other clients, real-user
usability, a full accessibility audit and multi-model reviewer diversity
remain unverified.
